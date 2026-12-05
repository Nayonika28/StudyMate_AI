"""StudyMate AI — Streamlit Frontend Entry Point (Stage 1)."""

import streamlit as st

from components.sidebar import render_sidebar
from config.settings import APP_NAME
from styles.theme import inject_global_styles
from views import (
    render_answer_improver,
    render_concept_explainer,
    render_dashboard,
    render_notes_summarizer,
    render_quiz_generator,
)


PAGE_HANDLERS = {
    "dashboard": render_dashboard,
    "notes_summarizer": render_notes_summarizer,
    "quiz_generator": render_quiz_generator,
    "answer_improver": render_answer_improver,
    "concept_explainer": render_concept_explainer,
}


def main() -> None:
    """Configure the Streamlit app and route to the active StudyMate AI view."""
    st.set_page_config(
        page_title=APP_NAME,
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    inject_global_styles()

    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "dashboard"

    active_page = render_sidebar(st.session_state["active_page"])
    handler = PAGE_HANDLERS.get(active_page, render_dashboard)
    handler()


if __name__ == "__main__":
    main()
