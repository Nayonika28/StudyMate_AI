"""Concept Explainer feature view."""

from typing import Any

import streamlit as st

from components.feature_shell import render_feature_workspace
from config.settings import FEATURE_CONFIGS


def _render_inputs() -> tuple[str, dict[str, Any]]:
    """Render input controls for Concept Explainer."""
    concept_text = st.text_area(
        "What concept or question would you like explained?",
        key="concept_explainer_input",
        height=190,
        placeholder=(
            "e.g., Bayes' Theorem, Dynamic Programming, CRISPR-Cas9, or "
            "why does inflation affect bond yields?"
        ),
    )

    opt_col1, opt_col2 = st.columns(2, gap="small")
    with opt_col1:
        explanation_level = st.selectbox(
            "Explanation Depth",
            options=[
                "Simple Intuition (ELI5)",
                "High School",
                "University",
                "Technical Deep Dive",
            ],
            index=1,
            key="concept_explainer_level",
        )
    with opt_col2:
        subject_area = st.text_input(
            "Subject Context (Optional)",
            key="concept_explainer_subject",
            placeholder="e.g., Computer Science, Biology, Economics",
        )

    check_col1, check_col2 = st.columns(2, gap="small")
    with check_col1:
        include_analogy = st.checkbox(
            "Include real-world analogy",
            value=True,
            key="concept_explainer_analogy",
        )
    with check_col2:
        include_example = st.checkbox(
            "Include worked example",
            value=True,
            key="concept_explainer_example",
        )

    return concept_text, {
        "depth": explanation_level,
        "subject": subject_area.strip() or None,
        "include_analogy": include_analogy,
        "include_example": include_example,
    }


_EXPLAINER_WIDGET_KEYS = (
    "concept_explainer_input",
    "concept_explainer_level",
    "concept_explainer_subject",
    "concept_explainer_analogy",
    "concept_explainer_example",
)


def _reset_explainer_inputs() -> None:
    """Clear all Concept Explainer widget state back to defaults."""
    for key in _EXPLAINER_WIDGET_KEYS:
        st.session_state.pop(key, None)


def render_concept_explainer() -> None:
    """Render the Concept Explainer workspace."""
    render_feature_workspace(
        spec=FEATURE_CONFIGS["concept_explainer"],
        render_inputs=_render_inputs,
        empty_warning="Please enter a concept or question before clicking Explain Concept.",
        on_reset=_reset_explainer_inputs,
    )
