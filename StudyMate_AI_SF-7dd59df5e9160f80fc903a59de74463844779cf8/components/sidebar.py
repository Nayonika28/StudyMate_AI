"""Sidebar navigation component for StudyMate AI."""

import html

import streamlit as st

from config.settings import APP_NAME, APP_VERSION, NAVIGATION_ITEMS
from services.ai_service import get_ai_service


def render_sidebar(active_page: str) -> str:
    """Render the StudyMate AI sidebar navigation and return the selected page key."""
    ai_service = get_ai_service()
    ai_connected = ai_service.is_connected
    if ai_connected:
        status_pill = "Gemini API Connected"
        status_desc = "AI responses are powered by Gemini via your local .env configuration."
        pill_class = "sm-status-pill sm-status-ok"
    else:
        status_pill = "API Key Not Found"
        status_desc = "Add GEMINI_API_KEY to your .env file to enable live AI generation."
        pill_class = "sm-status-pill"
    with st.sidebar:
        st.html(
            f"""
            <div class="sm-sidebar-brand">
                <p class="sm-sidebar-title">🎓 {html.escape(APP_NAME)}</p>
                <p class="sm-sidebar-subtitle">AI-Powered Student Workspace</p>
            </div>
            <div class="sm-nav-label">Navigation</div>
            """
        )

        for item in NAVIGATION_ITEMS:
            is_active = item["key"] == active_page
            button_type = "primary" if is_active else "secondary"
            label = f"{item['icon']}  {item['label']}"
            if st.button(
                label,
                key=f"nav_{item['key']}",
                type=button_type,
                width="stretch",
            ):
                if item["key"] != active_page:
                    st.session_state["active_page"] = item["key"]
                    st.rerun()

        st.html(
            f"""
            <div class="sm-status-card">
                <div class="{pill_class}">{html.escape(status_pill)}</div>
                <p class="sm-status-text">{html.escape(status_desc)}</p>
                <p class="sm-status-meta">
                    Model: {html.escape(ai_service.model_name)}<br>
                    Version {html.escape(APP_VERSION)}
                </p>
            </div>
            """
        )

    return st.session_state.get("active_page", active_page)
