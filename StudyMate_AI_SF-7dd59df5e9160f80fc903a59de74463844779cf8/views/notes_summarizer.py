"""Notes Summarizer feature view with document upload and manual text input."""

import hashlib
import html
from typing import Any

import streamlit as st

from components.feature_shell import render_feature_workspace
from config.settings import FEATURE_CONFIGS
from services.document_service import (
    MAX_FILE_SIZE_MB,
    DocumentExtractionResult,
    extract_document_text,
    format_file_size,
)


_UPLOADER_VERSION_KEY = "notes_uploader_version"
_DOC_CACHE_KEY = "notes_doc_cache"
_PREVIEW_CHAR_LIMIT = 1500


_INPUT_WIDGET_KEYS = (
    "notes_summarizer_input",
    "notes_summarizer_format",
    "notes_summarizer_depth",
    "notes_summarizer_focus",
    "notes_summarizer_source_choice",
)


def _clear_uploaded_document() -> None:
    """Reset the file uploader widget and cached extraction state."""
    st.session_state[_UPLOADER_VERSION_KEY] = st.session_state.get(_UPLOADER_VERSION_KEY, 0) + 1
    st.session_state.pop(_DOC_CACHE_KEY, None)
    for key in _INPUT_WIDGET_KEYS:
        st.session_state.pop(key, None)


def _extract_with_cache(filename: str, raw_bytes: bytes) -> DocumentExtractionResult:
    """Extract document text in memory, caching by file name and SHA-256 digest."""
    digest = hashlib.sha256(raw_bytes).hexdigest()
    cache_id = (filename, len(raw_bytes), digest)
    cached = st.session_state.get(_DOC_CACHE_KEY)
    if cached and cached.get("id") == cache_id:
        return cached["result"]

    result = extract_document_text(filename, raw_bytes)
    st.session_state[_DOC_CACHE_KEY] = {"id": cache_id, "result": result}
    return result


def _render_upload_section() -> DocumentExtractionResult | None:
    """Render the study document upload section, status, and preview."""
    if _UPLOADER_VERSION_KEY not in st.session_state:
        st.session_state[_UPLOADER_VERSION_KEY] = 0

    uploader_key = f"notes_file_uploader_{st.session_state[_UPLOADER_VERSION_KEY]}"
    uploaded_file = st.file_uploader(
        f"Upload study document (PDF, DOCX, TXT · Max {MAX_FILE_SIZE_MB} MB)",
        type=["pdf", "docx", "txt"],
        key=uploader_key,
        help="Uploaded files are processed in memory and are not stored permanently.",
    )

    if uploaded_file is None:
        st.session_state.pop(_DOC_CACHE_KEY, None)
        return None

    raw_bytes = uploaded_file.getvalue()
    result = _extract_with_cache(uploaded_file.name, raw_bytes)

    size_label = format_file_size(result.file_size_bytes)
    detail_suffix = f" · {result.detail_label}" if result.detail_label else ""

    meta_col, remove_col = st.columns([3.2, 1.0], gap="small")
    with meta_col:
        st.html(
            f"""
            <div class="sm-upload-meta">
                <span class="sm-upload-name">📄 {html.escape(result.filename)}</span>
                <span class="sm-upload-size">{html.escape(size_label + detail_suffix)}</span>
            </div>
            """
        )
    with remove_col:
        if st.button("Remove File", key="notes_remove_file", type="secondary", width="stretch"):
            _clear_uploaded_document()
            st.rerun()

    if not result.success:
        if result.error_code == "scanned_pdf":
            st.warning(result.status_message, icon="🖼️")
        else:
            st.error(result.status_message, icon="⚠️")
        return result

    st.success(result.status_message, icon="✅")

    word_count = len(result.extracted_text.split())
    char_count = len(result.extracted_text)
    preview_body = result.extracted_text[:_PREVIEW_CHAR_LIMIT]
    if char_count > _PREVIEW_CHAR_LIMIT:
        preview_body += "\n\n... [Preview truncated]"

    with st.expander(f"Preview Extracted Text ({word_count:,} words · {char_count:,} chars)", expanded=False):
        st.text_area(
            "Extracted document text preview",
            value=preview_body,
            height=150,
            disabled=True,
            label_visibility="collapsed",
            key=f"notes_preview_{st.session_state[_UPLOADER_VERSION_KEY]}",
        )

    return result


def _render_inputs() -> tuple[str, dict[str, Any]]:
    """Render document upload + manual text input controls for Notes Summarizer."""
    doc_result = _render_upload_section()

    st.markdown("**Or paste notes manually**")
    notes_text = st.text_area(
        "Paste your lecture notes or reading material",
        key="notes_summarizer_input",
        height=180,
        label_visibility="collapsed",
        placeholder=(
            "Paste lecture notes, textbook paragraphs, or class transcripts here..."
        ),
    )

    has_valid_doc = doc_result is not None and doc_result.success
    has_manual_text = bool(notes_text.strip())

    source_choice = "Manual Text Input"
    if has_valid_doc and has_manual_text:
        source_choice = st.radio(
            "Summarize from",
            options=["Uploaded Document", "Manual Text Input"],
            horizontal=True,
            key="notes_summarizer_source_choice",
        )
    elif has_valid_doc:
        source_choice = "Uploaded Document"

    opt_col1, opt_col2 = st.columns(2, gap="small")
    with opt_col1:
        summary_format = st.selectbox(
            "Summary Format",
            options=[
                "Bullet Points",
                "Cornell Study Notes",
                "Executive Paragraph",
                "Key Terms & Definitions",
            ],
            key="notes_summarizer_format",
        )
    with opt_col2:
        depth = st.selectbox(
            "Detail Level",
            options=["Concise", "Balanced", "Comprehensive"],
            index=1,
            key="notes_summarizer_depth",
        )

    focus_topic = st.text_input(
        "Focus Topic (Optional)",
        key="notes_summarizer_focus",
        placeholder="e.g., Causes, formulas, exam-relevant definitions",
    )

    options: dict[str, Any] = {
        "format": summary_format,
        "depth": depth,
        "focus_topic": focus_topic.strip() or None,
    }

    if source_choice == "Uploaded Document" and doc_result is not None and doc_result.success:
        options["source_type"] = "document"
        options["filename"] = doc_result.filename
        return doc_result.extracted_text, options

    if doc_result is not None and not doc_result.success and not has_manual_text:
        options["_validation_error"] = (
            f"{doc_result.status_message} Please remove or replace the file, or paste notes manually."
        )
        return "", options

    options["source_type"] = "manual"
    return notes_text, options


def render_notes_summarizer() -> None:
    """Render the Notes Summarizer workspace."""
    render_feature_workspace(
        spec=FEATURE_CONFIGS["notes_summarizer"],
        render_inputs=_render_inputs,
        empty_warning="Please upload a supported document or paste your study notes before clicking Generate Summary.",
        on_reset=_clear_uploaded_document,
    )
