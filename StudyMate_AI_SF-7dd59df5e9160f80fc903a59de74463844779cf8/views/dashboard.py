"""Dashboard overview page for StudyMate AI."""

import html

import streamlit as st

from components.cards import render_feature_card
from components.header import render_hero_banner
from config.settings import APP_NAME, APP_STAGE, APP_SUBTITLE, FEATURE_CONFIGS
from services.ai_service import get_ai_service


_CONN_TEST_KEY = "dashboard_conn_test"


def _render_connection_tester() -> None:
    """Render a button that runs a minimal live Gemini request and shows the result."""
    if st.button("Test Gemini Connection", key="dash_test_connection", type="secondary"):
        service = get_ai_service()
        try:
            reply = service.generate_response("Reply with exactly the word: OK")
            st.session_state[_CONN_TEST_KEY] = ("success", reply.strip()[:120])
        except Exception as exc:  # noqa: BLE001 - surface any service error to the user
            st.session_state[_CONN_TEST_KEY] = ("error", str(exc))
        st.rerun()

    result = st.session_state.get(_CONN_TEST_KEY)
    if result:
        status, detail = result
        if status == "success":
            st.success(f"Connection verified — Gemini replied: \"{detail}\"", icon="✅")
        else:
            st.error(f"Connection test failed: {detail}", icon="⚠️")


def render_dashboard() -> None:
    """Render the main StudyMate AI dashboard with overview metrics and feature cards."""
    ai_service = get_ai_service()
    ai_connected = ai_service.is_connected

    render_hero_banner(
        title=f"Welcome to {APP_NAME}",
        subtitle=(
            f"{APP_SUBTITLE} Summarize notes, generate quizzes, polish answers, and "
            "explain concepts — all in one focused workspace."
        ),
        badge=APP_STAGE,
    )

    metric_cols = st.columns(4, gap="medium")
    metrics = [
        (
            "Study Tools",
            "4 Modules",
            "Summarizer, Quiz, Improver & Explainer",
        ),
        (
            "Document Uploads",
            "PDF · DOCX · TXT",
            "Processed in memory, never stored",
        ),
        (
            "AI Engine",
            "Gemini" if ai_connected else "Not Connected",
            ai_service.model_name if ai_connected else "Set GEMINI_API_KEY in .env",
        ),
        (
            "Key Security",
            "Protected",
            "Server-side .env only, never exposed in UI",
        ),
    ]
    for col, (label, value, note) in zip(metric_cols, metrics):
        with col:
            value_class = ""
            if label == "AI Engine":
                value_class = " sm-metric-ok" if ai_connected else " sm-metric-warn"
            st.html(
                f"""
                <div class="sm-metric-card">
                    <div class="sm-metric-label">{html.escape(label)}</div>
                    <div class="sm-metric-value{value_class}">{html.escape(value)}</div>
                    <p class="sm-metric-note">{html.escape(note)}</p>
                </div>
                """
            )

    st.markdown("### Explore Study Workspaces")
    st.caption("Pick a tool below or use the sidebar navigation to get started.")

    ordered_keys = [
        "notes_summarizer",
        "quiz_generator",
        "answer_improver",
        "concept_explainer",
    ]

    for row_start in range(0, len(ordered_keys), 2):
        row_cols = st.columns(2, gap="large")
        for col, key in zip(row_cols, ordered_keys[row_start : row_start + 2]):
            spec = FEATURE_CONFIGS[key]
            with col:
                if render_feature_card(spec):
                    st.session_state["active_page"] = spec.key
                    st.rerun()

    st.markdown("### Gemini Integration Status")
    status_col, action_col = st.columns([2.2, 1.0], gap="large")
    with status_col:
        with st.container(border=True):
            if ai_connected:
                st.success(
                    f"**Connected** — requests are routed through `{ai_service.model_name}` "
                    "using your local `.env` configuration.",
                    icon="🟢",
                )
                st.markdown(
                    """
                    - `GEMINI_API_KEY` is loaded server-side via `python-dotenv`.
                    - All four workspaces use typed `AIRequest` / `AIResponse` contracts.
                    - Invalid keys, quota limits, and network failures are handled gracefully.
                    """
                )
            else:
                st.warning(
                    "**Not connected** — add `GEMINI_API_KEY=...` to your `.env` file and restart the app.",
                    icon="⚠️",
                )
                st.markdown(
                    """
                    1. Create a free API key from [Google AI Studio](https://aistudio.google.com/).
                    2. Add `GEMINI_API_KEY=your_key_here` to `.env` in the project root.
                    3. Restart `streamlit run app.py`.
                    """
                )
    with action_col:
        with st.container(border=True):
            st.markdown("**Quick Check**")
            st.caption("Run a minimal request to verify your key and quota.")
            _render_connection_tester()

    st.markdown("### Getting Started")
    tip_col, info_col = st.columns(2, gap="large")
    with tip_col:
        with st.container(border=True):
            st.markdown("**Tips for better results**")
            tips = [
                ("Upload or paste", "Give the AI real study material — notes, chapters, or slides — for sharper outputs."),
                ("Be specific", "Mention the subject, course level, or exam focus in optional fields."),
                ("Iterate", "Refine inputs and regenerate; each tool keeps your last response on screen."),
                ("Check the key", "Use the sidebar status card or the test button above if generation fails."),
            ]
            for idx, (title, body) in enumerate(tips, start=1):
                st.html(
                    f"""
                    <div class="sm-tip-item">
                        <span class="sm-tip-num">{idx}</span>
                        <p class="sm-tip-text"><strong>{title}</strong> — {body}</p>
                    </div>
                    """
                )
    with info_col:
        with st.container(border=True):
            st.markdown("**About this project**")
            st.markdown(
                f"""
                **{APP_NAME}** is a modular Streamlit application:

                - Frontend: `app.py` + `components/` + `views/`
                - AI layer: `services/ai_service.py` (Google Gemini)
                - Documents: `services/document_service.py` (in-memory extraction)
                - Styling: `styles/theme.py` (custom CSS design system)
                """
            )
