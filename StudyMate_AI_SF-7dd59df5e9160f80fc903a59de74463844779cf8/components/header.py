"""Header and hero banner components for StudyMate AI."""

import html

import streamlit as st

from config.settings import FeatureSpec


def render_hero_banner(title: str, subtitle: str, badge: str) -> None:
    """Render the gradient hero banner at the top of the dashboard."""
    st.html(
        f"""
        <div class="sm-hero-banner">
            <div class="sm-hero-chip">✨ {html.escape(badge)}</div>
            <h1 class="sm-hero-title">{html.escape(title)}</h1>
            <p class="sm-hero-desc">{html.escape(subtitle)}</p>
        </div>
        """
    )


def render_feature_header(spec: FeatureSpec) -> None:
    """Render a clean gradient-accented header card for an individual feature page."""
    st.html(
        f"""
        <div class="sm-feature-header">
            <div class="sm-feature-header-left">
                <div class="sm-icon-badge" style="background: {spec.accent_gradient};">
                    {html.escape(spec.icon)}
                </div>
                <div>
                    <h1 class="sm-feature-title">{html.escape(spec.title)}</h1>
                    <p class="sm-feature-desc">{html.escape(spec.full_description)}</p>
                </div>
            </div>
            <div class="sm-tag-pill">{html.escape(spec.badge_text)}</div>
        </div>
        """
    )
