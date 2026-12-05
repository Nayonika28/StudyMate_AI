"""Application metadata, navigation registry, and feature definitions."""

from dataclasses import dataclass


APP_NAME = "StudyMate AI"
APP_SUBTITLE = "Your modern AI-powered study companion for smarter learning."
APP_VERSION = "0.3.0"
APP_STAGE = "AI-Powered Study Suite"


@dataclass(frozen=True)
class FeatureSpec:
    """Metadata describing a StudyMate AI workspace tool."""

    key: str
    title: str
    nav_label: str
    icon: str
    accent_gradient: str
    badge_text: str
    short_description: str
    full_description: str
    input_title: str
    output_title: str
    action_label: str
    output_placeholder: str
    future_gemini_capability: str


FEATURE_CONFIGS: dict[str, FeatureSpec] = {
    "notes_summarizer": FeatureSpec(
        key="notes_summarizer",
        title="Notes Summarizer",
        nav_label="Notes Summarizer",
        icon="📝",
        accent_gradient="linear-gradient(135deg, #183D35 0%, #397A65 100%)",
        badge_text="Reading & Synthesis",
        short_description="Distill dense lecture notes or uploaded documents (PDF, DOCX, TXT) into crisp study summaries.",
        full_description=(
            "Upload a PDF, DOCX, or TXT study file—or paste lecture notes manually—and choose your "
            "preferred summary format and focus depth."
        ),
        input_title="Source Notes & Documents",
        output_title="Structured Summary",
        action_label="Generate Summary",
        output_placeholder=(
            "Your structured summary—complete with document overview, main headings, key points, "
            "definitions, and important facts—will appear here once generated."
        ),
        future_gemini_capability="gemini.summarize_notes",
    ),
    "quiz_generator": FeatureSpec(
        key="quiz_generator",
        title="Quiz Generator",
        nav_label="Quiz Generator",
        icon="🎯",
        accent_gradient="linear-gradient(135deg, #397A65 0%, #A9C5A8 100%)",
        badge_text="Active Recall",
        short_description="Turn any study material into practice questions tailored to your difficulty level.",
        full_description=(
            "Provide topic material or study notes, configure question format, count, and difficulty, "
            "and generate active-recall practice sets."
        ),
        input_title="Study Material or Topic",
        output_title="Generated Practice Quiz",
        action_label="Generate Quiz",
        output_placeholder=(
            "Your custom practice questions, answer choices, and explanations will appear "
            "here once you generate a quiz."
        ),
        future_gemini_capability="gemini.generate_quiz",
    ),
    "answer_improver": FeatureSpec(
        key="answer_improver",
        title="Answer Improver",
        nav_label="Answer Improver",
        icon="✨",
        accent_gradient="linear-gradient(135deg, #A9C5A8 0%, #E9DFC8 100%)",
        badge_text="Writing & Clarity",
        short_description="Refine draft responses for stronger academic clarity, structure, and rubric alignment.",
        full_description=(
            "Enter the assignment prompt alongside your draft answer to get targeted clarity, "
            "structure, and academic tone improvements."
        ),
        input_title="Draft Answer & Context",
        output_title="Refined Answer & Feedback",
        action_label="Improve Answer",
        output_placeholder=(
            "Your polished response, structural suggestions, and clarity feedback will appear "
            "here once you improve a draft."
        ),
        future_gemini_capability="gemini.improve_answer",
    ),
    "concept_explainer": FeatureSpec(
        key="concept_explainer",
        title="Concept Explainer",
        nav_label="Concept Explainer",
        icon="💡",
        accent_gradient="linear-gradient(135deg, #397A65 0%, #E9DFC8 100%)",
        badge_text="Deep Understanding",
        short_description="Break down complex theories into intuitive explanations, analogies, and examples.",
        full_description=(
            "Type any tricky concept, theorem, or process and select your target learning level for "
            "an intuitive, step-by-step breakdown."
        ),
        input_title="Concept & Learning Goals",
        output_title="Concept Breakdown",
        action_label="Explain Concept",
        output_placeholder=(
            "Step-by-step intuition, real-world analogies, and worked examples will appear "
            "here once you request an explanation."
        ),
        future_gemini_capability="gemini.explain_concept",
    ),
}

NAVIGATION_ITEMS: list[dict[str, str]] = [
    {"key": "dashboard", "label": "Dashboard", "icon": "🏠"},
    {"key": "notes_summarizer", "label": "Notes Summarizer", "icon": "📝"},
    {"key": "quiz_generator", "label": "Quiz Generator", "icon": "🎯"},
    {"key": "answer_improver", "label": "Answer Improver", "icon": "✨"},
    {"key": "concept_explainer", "label": "Concept Explainer", "icon": "💡"},
]
