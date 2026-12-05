"""Reusable card and output display components for StudyMate AI."""

import html

import streamlit as st

from config.settings import FeatureSpec
from services.ai_service import AIResponse


def render_feature_card(spec: FeatureSpec) -> bool:
    """Render a dashboard feature card with a launch button. Returns True if clicked."""
    st.html(
        f"""
        <div class="sm-feature-card">
            <div class="sm-card-top">
                <div class="sm-card-icon" style="background: {spec.accent_gradient};">
                    {html.escape(spec.icon)}
                </div>
                <span class="sm-tag-pill">{html.escape(spec.badge_text)}</span>
            </div>
            <h3 class="sm-card-title">{html.escape(spec.title)}</h3>
            <p class="sm-card-desc">{html.escape(spec.short_description)}</p>
        </div>
        """
    )
    return st.button(
        f"Open {spec.title} →",
        key=f"launch_{spec.key}",
        type="secondary",
        width="stretch",
    )


def _format_option_items(options: dict[str, object]) -> str:
    """Build HTML grid items summarizing selected workspace options."""
    items_html = []
    for key, value in options.items():
        if value is None or value == "":
            continue
        pretty_key = html.escape(key.replace("_", " ").title())
        pretty_val = html.escape(str(value))
        items_html.append(
            f"""
            <div class="sm-meta-item">
                <div class="sm-meta-key">{pretty_key}</div>
                <div class="sm-meta-val">{pretty_val}</div>
            </div>
            """
        )
    return "".join(items_html)


def render_output_panel(spec: FeatureSpec, response: AIResponse | None) -> None:
    """Render the right-hand output card for idle, Stage 1 pending, or future AI results."""
    st.html(
        f"""
        <div class="sm-panel-header">
            <h3 class="sm-panel-title">📤 {html.escape(spec.output_title)}</h3>
            <span class="sm-panel-sub">Output Workspace</span>
        </div>
        """
    )

    if response is None:
        st.html(
            f"""
            <div class="sm-output-empty">
                <div class="sm-output-empty-icon">{html.escape(spec.icon)}</div>
                <h4 class="sm-output-empty-title">Ready for your input</h4>
                <p class="sm-output-empty-text">{html.escape(spec.output_placeholder)}</p>
            </div>
            """
        )
        return

    if response.status == "not_connected":
        summary = response.request_summary
        word_count = summary.get("word_count", 0)
        char_count = summary.get("char_count", 0)
        options = summary.get("options", {})
        options_html = _format_option_items(options)

        st.html(
            f"""
            <div class="sm-output-pending">
                <div class="sm-output-pending-badge">🔌 Gemini API Not Connected</div>
                <h4 class="sm-output-pending-title">Request Prepared Successfully</h4>
                <p class="sm-output-pending-text">{html.escape(response.message)}</p>
                <div class="sm-meta-grid">
                    <div class="sm-meta-item">
                        <div class="sm-meta-key">Words Captured</div>
                        <div class="sm-meta-val">{word_count}</div>
                    </div>
                    <div class="sm-meta-item">
                        <div class="sm-meta-key">Characters</div>
                        <div class="sm-meta-val">{char_count}</div>
                    </div>
                    <div class="sm-meta-item">
                        <div class="sm-meta-key">Target Hook</div>
                        <div class="sm-meta-val">{html.escape(response.capability)}</div>
                    </div>
                    {options_html}
                </div>
            </div>
            """
        )
        st.caption(f"Last prepared at {response.timestamp_utc}")
        return

    if response.status == "success" and response.content:
        model_label = response.model_name or "Gemini"
        chunks_used = response.request_summary.get("chunks_processed")
        chunk_note = f" · {chunks_used} chunks combined" if chunks_used and chunks_used > 1 else ""
        st.html(
            f"""
            <div class="sm-output-success-meta">
                ✨ Generated with <strong>{html.escape(model_label)}</strong>{html.escape(chunk_note)}
                · {html.escape(response.timestamp_utc)}
            </div>
            """
        )
        st.markdown(response.content)
        return

    st.html(
        f"""
        <div class="sm-output-error">
            <div class="sm-output-error-badge">⚠️ Generation Failed</div>
            <h4 class="sm-output-error-title">Something went wrong</h4>
            <p class="sm-output-error-text">{html.escape(response.message)}</p>
        </div>
        """
    )
