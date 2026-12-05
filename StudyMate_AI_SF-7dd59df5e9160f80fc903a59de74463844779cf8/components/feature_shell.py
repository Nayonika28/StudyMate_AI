"""Reusable two-column workspace shell shared by all four StudyMate AI features."""

from collections.abc import Callable
import html
from typing import Any

import streamlit as st

from components.cards import render_output_panel
from components.header import render_feature_header
from config.settings import FeatureSpec
from services.ai_service import AIRequest, AIResponse, get_ai_service


InputRenderer = Callable[[], tuple[str, dict[str, Any]]]


def _validate_primary_input(text: str, empty_warning: str) -> str | None:
    """Return a user-friendly warning message if input is empty or non-meaningful."""
    cleaned = text.strip()
    if not cleaned:
        return empty_warning
    if len(cleaned) < 3 or not any(ch.isalnum() for ch in cleaned):
        return "Please enter meaningful study text (at least 3 characters with letters or numbers)."
    return None


def render_feature_workspace(
    spec: FeatureSpec,
    render_inputs: InputRenderer,
    empty_warning: str,
    on_reset: Callable[[], None] | None = None,
) -> None:
    """Render a consistent feature header, input column, action bar, and output column."""
    render_feature_header(spec)

    state_key = f"response_{spec.key}"
    if state_key not in st.session_state:
        st.session_state[state_key] = None

    input_col, output_col = st.columns([1.05, 1.0], gap="large")

    with input_col:
        with st.container(border=True):
            st.html(
                f"""
                <div class="sm-panel-header">
                    <h3 class="sm-panel-title">📥 {html.escape(spec.input_title)}</h3>
                    <span class="sm-panel-sub">Configure &amp; Submit</span>
                </div>
                """
            )

            primary_text, options = render_inputs()

            btn_col, clear_col = st.columns([2.2, 1.0], gap="small")
            with btn_col:
                submitted = st.button(
                    f"{spec.icon}  {spec.action_label}",
                    key=f"submit_{spec.key}",
                    type="primary",
                    width="stretch",
                )
            with clear_col:
                cleared = st.button(
                    "Reset",
                    key=f"clear_{spec.key}",
                    type="secondary",
                    width="stretch",
                )

            if cleared:
                st.session_state[state_key] = None
                if on_reset is not None:
                    on_reset()
                st.rerun()

            if submitted:
                validation_override = options.pop("_validation_error", None)
                validation_error = validation_override or _validate_primary_input(primary_text, empty_warning)
                if validation_error:
                    st.warning(validation_error)
                else:
                    service = get_ai_service()
                    request = AIRequest(
                        feature_key=spec.key,
                        capability=spec.future_gemini_capability,
                        primary_input=primary_text,
                        options=options,
                    )
                    with st.spinner(f"{spec.icon}  Generating with Gemini — this can take a few seconds..."):
                        st.session_state[state_key] = service.submit_request(request)

    with output_col:
        with st.container(border=True):
            response: AIResponse | None = st.session_state.get(state_key)
            render_output_panel(spec, response)
