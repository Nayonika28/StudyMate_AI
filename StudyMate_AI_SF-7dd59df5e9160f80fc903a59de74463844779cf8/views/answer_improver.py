"""Answer Improver feature view."""

from typing import Any

import streamlit as st

from components.feature_shell import render_feature_workspace
from config.settings import FEATURE_CONFIGS


def _render_inputs() -> tuple[str, dict[str, Any]]:
    """Render input controls for Answer Improver."""
    assignment_prompt = st.text_input(
        "Assignment Question / Rubric Context (Optional)",
        key="answer_improver_prompt",
        placeholder="e.g., Explain how supply shocks affect short-run inflation.",
    )

    draft_answer = st.text_area(
        "Your Draft Answer",
        key="answer_improver_input",
        height=205,
        placeholder="Paste or type your draft answer here for clarity and structure refinement...",
    )

    opt_col1, opt_col2 = st.columns(2, gap="small")
    with opt_col1:
        goal = st.selectbox(
            "Improvement Goal",
            options=[
                "Clarity & Flow",
                "Academic Tone",
                "Conciseness",
                "Argument Strength",
            ],
            key="answer_improver_goal",
        )
    with opt_col2:
        level = st.selectbox(
            "Academic Level",
            options=["High School", "Undergraduate", "Graduate"],
            index=1,
            key="answer_improver_level",
        )

    return draft_answer, {
        "assignment_prompt": assignment_prompt.strip() or None,
        "goal": goal,
        "academic_level": level,
    }


_IMPROVER_WIDGET_KEYS = (
    "answer_improver_prompt",
    "answer_improver_input",
    "answer_improver_goal",
    "answer_improver_level",
)


def _reset_improver_inputs() -> None:
    """Clear all Answer Improver widget state back to defaults."""
    for key in _IMPROVER_WIDGET_KEYS:
        st.session_state.pop(key, None)


def render_answer_improver() -> None:
    """Render the Answer Improver workspace."""
    render_feature_workspace(
        spec=FEATURE_CONFIGS["answer_improver"],
        render_inputs=_render_inputs,
        empty_warning="Please enter your draft answer before clicking Improve Answer.",
        on_reset=_reset_improver_inputs,
    )
