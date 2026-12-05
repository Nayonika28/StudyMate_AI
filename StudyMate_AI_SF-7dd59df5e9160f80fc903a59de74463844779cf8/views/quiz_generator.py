"""Quiz Generator feature view."""

from typing import Any

import streamlit as st

from components.feature_shell import render_feature_workspace
from config.settings import FEATURE_CONFIGS


def _render_inputs() -> tuple[str, dict[str, Any]]:
    """Render input controls for Quiz Generator."""
    source_material = st.text_area(
        "Enter a topic or paste study notes",
        key="quiz_generator_input",
        height=210,
        placeholder=(
            "Paste study notes or describe a topic (e.g., Cellular Respiration, "
            "World War II Causes, Python Data Structures)..."
        ),
    )

    opt_col1, opt_col2 = st.columns(2, gap="small")
    with opt_col1:
        question_type = st.selectbox(
            "Question Format",
            options=[
                "Multiple Choice",
                "Short Answer",
                "True / False",
                "Mixed Practice",
            ],
            key="quiz_generator_type",
        )
    with opt_col2:
        difficulty = st.selectbox(
            "Difficulty",
            options=["Beginner", "Intermediate", "Exam-Level"],
            index=1,
            key="quiz_generator_difficulty",
        )

    question_count = st.slider(
        "Number of Questions",
        min_value=3,
        max_value=15,
        value=5,
        step=1,
        key="quiz_generator_count",
    )

    return source_material, {
        "question_type": question_type,
        "difficulty": difficulty,
        "question_count": question_count,
    }


_QUIZ_WIDGET_KEYS = (
    "quiz_generator_input",
    "quiz_generator_type",
    "quiz_generator_difficulty",
    "quiz_generator_count",
)


def _reset_quiz_inputs() -> None:
    """Clear all Quiz Generator widget state back to defaults."""
    for key in _QUIZ_WIDGET_KEYS:
        st.session_state.pop(key, None)


def render_quiz_generator() -> None:
    """Render the Quiz Generator workspace."""
    render_feature_workspace(
        spec=FEATURE_CONFIGS["quiz_generator"],
        render_inputs=_render_inputs,
        empty_warning="Please enter a topic or study material before generating a quiz.",
        on_reset=_reset_quiz_inputs,
    )
