"""Gemini AI service integration for StudyMate AI.

Loads GEMINI_API_KEY securely from `.env` via python-dotenv, initializes the
official `google-genai` client, formats feature-specific study prompts, and
handles invalid keys, rate/quota limits, and network failures cleanly without
ever exposing the API key to frontend code.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from google import genai
from google.genai import errors
import httpx
import httpx2
import requests


_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_ENV_PATH = _PROJECT_ROOT / ".env"

DEFAULT_GEMINI_MODEL = "gemini-3.5-flash-lite"
DOCUMENT_CHUNK_SIZE = 12000
DOCUMENT_CHUNK_OVERLAP = 400
_CLIENT_CACHE: dict[str, genai.Client] = {}


@dataclass(frozen=True)
class AIRequest:
    """Structured request payload sent from a feature view to the AI service."""

    feature_key: str
    capability: str
    primary_input: str
    options: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AIResponse:
    """Structured response returned to the feature output panel."""

    status: str  # "success", "error", or "not_connected"
    feature_key: str
    capability: str
    message: str
    content: str | None = None
    model_name: str | None = None
    request_summary: dict[str, Any] = field(default_factory=dict)
    timestamp_utc: str = field(
        default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    )


def _load_gemini_api_key() -> str:
    """Load GEMINI_API_KEY from `.env` / environment without exposing it."""
    if _ENV_PATH.exists():
        load_dotenv(dotenv_path=_ENV_PATH, override=False)
    else:
        load_dotenv(override=False)
    return os.getenv("GEMINI_API_KEY", "").strip()


def split_text_into_chunks(
    text: str,
    chunk_size: int = DOCUMENT_CHUNK_SIZE,
    overlap: int = DOCUMENT_CHUNK_OVERLAP,
) -> list[str]:
    """Split large document text into overlapping chunks along natural boundaries."""
    cleaned = text.strip()
    if not cleaned:
        return []
    if len(cleaned) <= chunk_size:
        return [cleaned]

    chunks: list[str] = []
    start = 0
    total_len = len(cleaned)

    while start < total_len:
        end = min(start + chunk_size, total_len)
        if end < total_len:
            split_at = cleaned.rfind("\n\n", start + chunk_size // 2, end)
            if split_at == -1:
                split_at = cleaned.rfind("\n", start + chunk_size // 2, end)
            if split_at == -1:
                split_at = cleaned.rfind(" ", start + chunk_size // 2, end)
            if split_at > start:
                end = split_at

        chunk = cleaned[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= total_len:
            break
        start = max(end - overlap, start + 1)

    return chunks


def _build_document_summary_prompt(
    text: str,
    fmt: str,
    depth: str,
    focus: str,
    filename: str | None = None,
) -> str:
    """Build a structured study summary prompt for uploaded documents."""
    doc_label = f"Document: {filename}\n" if filename else ""
    return (
        "You are StudyMate AI, an expert academic study assistant.\n"
        f"Summarize the following study document in '{fmt}' style at a '{depth}' detail level.\n"
        f"Focus topic/priority: {focus}.\n"
        "Organize your response with these exact Markdown sections:\n"
        "## Document Overview\n"
        "## Main Headings\n"
        "## Important Concepts\n"
        "## Key Points\n"
        "## Definitions\n"
        "## Important Facts\n\n"
        "Be accurate to the source material and omit unsupported claims.\n\n"
        f"{doc_label}Study Material:\n{text}"
    )


def _build_chunk_summary_prompt(
    chunk_text: str,
    chunk_index: int,
    total_chunks: int,
    depth: str,
    focus: str,
) -> str:
    """Build a prompt to summarize one chunk of a large study document."""
    return (
        "You are StudyMate AI, an expert academic study assistant.\n"
        f"You are analyzing section {chunk_index} of {total_chunks} of a larger study document.\n"
        f"Detail level: {depth}. Focus priority: {focus}.\n"
        "Extract the section's main headings/topics, important concepts, key points, "
        "definitions, and important facts accurately in concise Markdown.\n\n"
        f"Section {chunk_index} Content:\n{chunk_text}"
    )


def _build_combine_summaries_prompt(
    chunk_summaries: list[str],
    fmt: str,
    depth: str,
    focus: str,
    filename: str | None = None,
) -> str:
    """Build a synthesis prompt combining multiple chunk summaries into one unified guide."""
    joined = "\n\n---\n\n".join(
        f"### Section {idx} Notes\n{summary}" for idx, summary in enumerate(chunk_summaries, start=1)
    )
    doc_label = f"Document: {filename}\n" if filename else ""
    return (
        "You are StudyMate AI, an expert academic study assistant.\n"
        f"Combine the following section summaries into ONE cohesive, non-repetitive study guide "
        f"using '{fmt}' formatting at a '{depth}' detail level.\n"
        f"Focus topic/priority: {focus}.\n"
        "Use these exact Markdown sections:\n"
        "## Document Overview\n"
        "## Main Headings\n"
        "## Important Concepts\n"
        "## Key Points\n"
        "## Definitions\n"
        "## Important Facts\n\n"
        f"{doc_label}Section Summaries:\n{joined}"
    )


def _build_prompt(request: AIRequest) -> str:
    """Construct a structured instructional prompt for the requested feature."""
    user_text = request.primary_input.strip()
    opts = request.options

    if request.feature_key == "notes_summarizer":
        fmt = opts.get("format", "Bullet Points")
        depth = opts.get("depth", "Balanced")
        focus = opts.get("focus_topic") or "All major concepts"
        if opts.get("source_type") == "document":
            return _build_document_summary_prompt(
                text=user_text,
                fmt=fmt,
                depth=depth,
                focus=focus,
                filename=opts.get("filename"),
            )
        return (
            "You are StudyMate AI, an expert academic study assistant.\n"
            f"Summarize the following study notes using the '{fmt}' format at a '{depth}' detail level.\n"
            f"Focus topic/priority: {focus}.\n"
            "Use clean Markdown headings and bullet points so a student can review efficiently.\n\n"
            f"Study Notes:\n{user_text}"
        )

    if request.feature_key == "quiz_generator":
        q_type = opts.get("question_type", "Multiple Choice")
        difficulty = opts.get("difficulty", "Intermediate")
        count = opts.get("question_count", 5)
        return (
            "You are StudyMate AI, an expert academic quiz designer.\n"
            f"Create a {count}-question practice quiz in '{q_type}' format at '{difficulty}' difficulty.\n"
            "Clearly number each question, and provide an 'Answer Key & Brief Explanations' section at the end.\n\n"
            f"Topic / Study Material:\n{user_text}"
        )

    if request.feature_key == "answer_improver":
        prompt_ctx = opts.get("assignment_prompt") or "Not specified"
        goal = opts.get("goal", "Clarity & Flow")
        level = opts.get("academic_level", "Undergraduate")
        return (
            "You are StudyMate AI, an academic writing coach.\n"
            f"Improve the student's draft answer with primary focus on '{goal}' at an '{level}' academic level.\n"
            f"Assignment prompt / context: {prompt_ctx}\n\n"
            "Return:\n"
            "1. **Improved Answer**\n"
            "2. **Key Improvements Made** (concise bullet points)\n\n"
            f"Student Draft:\n{user_text}"
        )

    if request.feature_key == "concept_explainer":
        depth = opts.get("depth", "High School")
        subject = opts.get("subject") or "General"
        analogy = "Include a clear real-world analogy." if opts.get("include_analogy", True) else ""
        example = "Include a step-by-step worked example." if opts.get("include_example", True) else ""
        return (
            "You are StudyMate AI, a patient and clear tutor.\n"
            f"Explain the following concept for a '{depth}' level learner (Subject: {subject}).\n"
            f"{analogy} {example}\n"
            "Use clear Markdown sections.\n\n"
            f"Concept / Question:\n{user_text}"
        )

    return user_text


def _classify_client_error(exc: errors.ClientError, model_name: str = DEFAULT_GEMINI_MODEL) -> str:
    """Map Gemini 4xx ClientError exceptions into safe, user-friendly messages."""
    code = getattr(exc, "code", None)
    raw_msg = (getattr(exc, "message", None) or str(exc)).lower()

    if code in (401, 403) or "api key" in raw_msg or "api_key_invalid" in raw_msg or "permission" in raw_msg:
        return (
            "Authentication failed: Your GEMINI_API_KEY appears invalid, expired, or lacks "
            "permission for the Gemini API. Please verify it in your .env file."
        )
    if code == 429 or "quota" in raw_msg or "rate limit" in raw_msg or "resource_exhausted" in raw_msg:
        return (
            "API rate limit or quota exceeded (HTTP 429). Please wait a short while before "
            "retrying or check your Gemini API usage limits."
        )
    if code == 404:
        return (
            f"Requested Gemini model ('{model_name}') was not found or is not "
            "available for your account."
        )
    return f"Request rejected by Gemini API (HTTP {code or '4xx'}). Please check your input and try again."


class StudyMateAIService:
    """Gemini API service wrapper for StudyMate AI."""

    def __init__(self, model_name: str | None = None) -> None:
        self._api_key = _load_gemini_api_key()
        self.model_name = (model_name or os.getenv("GEMINI_MODEL", "")).strip() or DEFAULT_GEMINI_MODEL
        self.provider_name = "Google Gemini"
        self._client: genai.Client | None = None

    @property
    def is_connected(self) -> bool:
        """Return True when a non-empty GEMINI_API_KEY is configured."""
        return bool(self._api_key)

    def _get_client(self) -> genai.Client:
        """Lazily initialize and reuse the Gemini API client per API key."""
        if not self._api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing. Add GEMINI_API_KEY to your .env file and restart the app."
            )
        if self._client is None:
            cached = _CLIENT_CACHE.get(self._api_key)
            if cached is None:
                cached = genai.Client(api_key=self._api_key)
                _CLIENT_CACHE[self._api_key] = cached
            self._client = cached
        return self._client

    def generate_response(self, prompt: str) -> str:
        """Send a plain text prompt to Gemini and return the generated text.

        Raises descriptive RuntimeError / ValueError messages on failure without
        exposing the API key.
        """
        cleaned_prompt = prompt.strip()
        if not cleaned_prompt:
            raise ValueError("Prompt cannot be empty.")

        client = self._get_client()
        try:
            response = client.models.generate_content(
                model=self.model_name,
                contents=cleaned_prompt,
            )
        except errors.ClientError as exc:
            raise RuntimeError(_classify_client_error(exc, model_name=self.model_name)) from exc
        except errors.ServerError as exc:
            code = getattr(exc, "code", None)
            raise RuntimeError(
                f"Gemini server error (HTTP {code or '5xx'}). The service may be temporarily unavailable; please try again."
            ) from exc
        except errors.APIError as exc:
            code = getattr(exc, "code", None)
            raise RuntimeError(
                f"Gemini API error (code {code or 'unknown'}). Please try again."
            ) from exc
        except (
            httpx2.RequestError,
            httpx.RequestError,
            requests.exceptions.RequestException,
            ConnectionError,
            TimeoutError,
            OSError,
        ) as exc:
            raise RuntimeError(
                "Network failure while connecting to the Gemini API. Please check your internet connection and retry."
            ) from exc

        text = getattr(response, "text", None)
        if not text or not text.strip():
            raise RuntimeError("Gemini returned an empty response. Try rephrasing or shortening your input.")
        return text.strip()

    def _summarize_large_notes(self, request: AIRequest) -> tuple[str, int]:
        """Split large notes/documents into chunks, summarize each, and combine them."""
        opts = request.options
        fmt = opts.get("format", "Bullet Points")
        depth = opts.get("depth", "Balanced")
        focus = opts.get("focus_topic") or "All major concepts"
        filename = opts.get("filename")

        chunks = split_text_into_chunks(request.primary_input)
        if len(chunks) <= 1:
            return self.generate_response(_build_prompt(request)), 1

        chunk_summaries: list[str] = []
        total = len(chunks)
        for idx, chunk in enumerate(chunks, start=1):
            chunk_prompt = _build_chunk_summary_prompt(
                chunk_text=chunk,
                chunk_index=idx,
                total_chunks=total,
                depth=depth,
                focus=focus,
            )
            chunk_summaries.append(self.generate_response(chunk_prompt))

        combine_prompt = _build_combine_summaries_prompt(
            chunk_summaries=chunk_summaries,
            fmt=fmt,
            depth=depth,
            focus=focus,
            filename=filename,
        )
        return self.generate_response(combine_prompt), total

    def submit_request(self, request: AIRequest) -> AIResponse:
        """Execute an AIRequest against Gemini and return a structured AIResponse."""
        cleaned_text = request.primary_input.strip()
        summary = {
            "capability": request.capability,
            "word_count": len(cleaned_text.split()) if cleaned_text else 0,
            "char_count": len(cleaned_text),
            "options": dict(request.options),
        }

        if not self.is_connected:
            return AIResponse(
                status="error",
                feature_key=request.feature_key,
                capability=request.capability,
                message=(
                    "GEMINI_API_KEY was not found. Please set GEMINI_API_KEY in your .env file."
                ),
                model_name=self.model_name,
                request_summary=summary,
            )

        try:
            if request.feature_key == "notes_summarizer" and len(cleaned_text) > DOCUMENT_CHUNK_SIZE:
                generated_text, chunks_used = self._summarize_large_notes(request)
                summary["chunks_processed"] = chunks_used
            else:
                prompt = _build_prompt(request)
                generated_text = self.generate_response(prompt)
        except (ValueError, RuntimeError) as exc:
            return AIResponse(
                status="error",
                feature_key=request.feature_key,
                capability=request.capability,
                message=str(exc),
                model_name=self.model_name,
                request_summary=summary,
            )

        return AIResponse(
            status="success",
            feature_key=request.feature_key,
            capability=request.capability,
            message="Generated successfully with Gemini.",
            content=generated_text,
            model_name=self.model_name,
            request_summary=summary,
        )


def get_ai_service() -> StudyMateAIService:
    """Return a configured StudyMateAIService instance."""
    return StudyMateAIService()
