"""Global CSS theme and responsive visual styling for StudyMate AI.

Design system: "Sage Emerald – Premium Academic AI"
Palette: Deep Forest #183D35 · Emerald #397A65 · Soft Sage #A9C5A8 ·
Light Sage #DCE8D8 · Champagne Beige #E9DFC8 · Warm Ivory #F5F1E8 ·
Soft Charcoal #26332F · White #FFFFFF.
"""

import streamlit as st


_THEME_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

:root {
    --sm-bg: #F5F1E8;
    --sm-surface: #FFFFFF;
    --sm-surface-soft: #F0EBDF;
    --sm-text: #26332F;
    --sm-text-muted: #45564F;
    --sm-text-subtle: #64766C;
    --sm-border: #E2DCC8;
    --sm-border-strong: #CFC4A8;
    --sm-primary: #397A65;
    --sm-secondary: #183D35;
    --sm-accent: #A9C5A8;
    --sm-success: #397A65;
    --sm-warning: #9A6B1F;
    --sm-error: #A8432F;
    --sm-gradient-hero: linear-gradient(115deg, #183D35 0%, #245244 40%, #397A65 72%, #A9C5A8 115%);
    --sm-gradient-soft: linear-gradient(135deg, rgba(57, 122, 101, 0.09) 0%, rgba(169, 197, 168, 0.14) 55%, rgba(233, 223, 200, 0.22) 100%);
    --sm-shadow-sm: 0 1px 3px rgba(24, 61, 53, 0.07), 0 4px 14px rgba(24, 61, 53, 0.05);
    --sm-shadow-md: 0 10px 30px rgba(24, 61, 53, 0.12);
    --sm-radius-lg: 16px;
    --sm-radius-md: 12px;
}

/* Global typography & ambient background */
html, body, [class*="css"], .stApp {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    color: var(--sm-text);
}

.stApp {
    background:
        radial-gradient(circle at 10% 0%, rgba(169, 197, 168, 0.28) 0%, transparent 34%),
        radial-gradient(circle at 90% 6%, rgba(233, 223, 200, 0.45) 0%, transparent 32%),
        radial-gradient(circle at 50% 100%, rgba(57, 122, 101, 0.06) 0%, transparent 36%),
        #F5F1E8;
}

::selection {
    background: rgba(169, 197, 168, 0.55);
}

h1, h2, h3, h4, .sm-heading {
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
    letter-spacing: -0.02em;
}

/* Links */
section[data-testid="stMain"] a {
    color: var(--sm-primary);
    text-decoration: none;
}

section[data-testid="stMain"] a:hover {
    text-decoration: underline;
}

/* Main container spacing */
.block-container {
    padding-top: 1.75rem;
    padding-bottom: 3rem;
    max-width: 1240px;
}

/* Hide default Streamlit footer & keep header subtle */
footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: rgba(245, 241, 232, 0.82);
    backdrop-filter: blur(10px);
}

/* Sidebar styling */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #142E27 0%, #183D35 52%, #24503F 100%);
    border-right: 1px solid rgba(255, 255, 255, 0.07);
}

section[data-testid="stSidebar"] * {
    color: #EAF1E4;
}

section[data-testid="stSidebar"] .sm-sidebar-brand {
    padding: 0.85rem 0.95rem;
    border-radius: 16px;
    background: linear-gradient(135deg, rgba(169, 197, 168, 0.14), rgba(255, 255, 255, 0.04));
    border: 1px solid rgba(169, 197, 168, 0.22);
    margin-bottom: 1rem;
}

section[data-testid="stSidebar"] .sm-sidebar-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.22rem;
    font-weight: 800;
    color: #FFFFFF;
    margin: 0;
    line-height: 1.2;
}

section[data-testid="stSidebar"] .sm-sidebar-subtitle {
    font-size: 0.76rem;
    color: #B9CBB6;
    margin-top: 0.22rem;
    margin-bottom: 0;
}

section[data-testid="stSidebar"] .sm-nav-label {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #8FA894;
    margin: 0.85rem 0 0.45rem 0.25rem;
}

/* Sidebar navigation buttons */
section[data-testid="stSidebar"] div.stButton > button {
    width: 100%;
    justify-content: flex-start;
    text-align: left;
    border-radius: 10px;
    padding: 0.58rem 0.85rem;
    font-weight: 500;
    font-size: 0.92rem;
    border: 1px solid transparent;
    background: transparent;
    color: #CFE0C9;
    transition: background 0.15s ease, color 0.15s ease;
}

section[data-testid="stSidebar"] div.stButton > button:hover {
    background: rgba(169, 197, 168, 0.12);
    color: #FFFFFF;
}

section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #397A65 0%, #4E8B74 100%);
    border: 1px solid rgba(169, 197, 168, 0.35);
    color: #FFFFFF;
    font-weight: 600;
    box-shadow: 0 6px 16px rgba(20, 46, 39, 0.45);
}

section[data-testid="stSidebar"] div.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #326A57 0%, #437A64 100%);
}

/* Sidebar status card */
section[data-testid="stSidebar"] .sm-status-card {
    margin-top: 1.1rem;
    padding: 0.85rem 0.95rem;
    border-radius: 14px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(169, 197, 168, 0.20);
}

section[data-testid="stSidebar"] .sm-status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.22rem 0.6rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 600;
    background: rgba(233, 223, 200, 0.16);
    color: #E9DFC8;
    border: 1px solid rgba(233, 223, 200, 0.35);
    margin-bottom: 0.45rem;
}

section[data-testid="stSidebar"] .sm-status-pill.sm-status-ok {
    background: rgba(169, 197, 168, 0.18);
    color: #DCE8D8;
    border-color: rgba(169, 197, 168, 0.45);
}

section[data-testid="stSidebar"] .sm-status-text {
    font-size: 0.78rem;
    line-height: 1.45;
    color: #CFE0C9;
    margin: 0;
}

section[data-testid="stSidebar"] .sm-status-meta {
    font-size: 0.72rem;
    color: #8FA894;
    margin-top: 0.55rem;
    margin-bottom: 0;
    border-top: 1px solid rgba(169, 197, 168, 0.16);
    padding-top: 0.55rem;
}

/* Hero & Feature Banners */
.sm-hero-banner {
    background: var(--sm-gradient-hero);
    border-radius: 20px;
    padding: 2.1rem 2.3rem;
    color: #FFFFFF;
    box-shadow: 0 16px 40px rgba(24, 61, 53, 0.28);
    position: relative;
    overflow: hidden;
    margin-bottom: 1.5rem;
}

.sm-hero-banner::after {
    content: "";
    position: absolute;
    top: -50%;
    right: -8%;
    width: 360px;
    height: 360px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(233, 223, 200, 0.20) 0%, transparent 70%);
    pointer-events: none;
}

.sm-hero-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.24);
    padding: 0.28rem 0.75rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    color: #FFFFFF;
    margin-bottom: 0.85rem;
}

.sm-hero-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(1.6rem, 3vw, 2.3rem);
    font-weight: 800;
    line-height: 1.18;
    margin: 0 0 0.55rem 0;
    color: #FFFFFF;
}

.sm-hero-desc {
    font-size: 0.98rem;
    line-height: 1.6;
    color: rgba(250, 246, 234, 0.94);
    max-width: 720px;
    margin: 0;
}

/* Section headings outside hero */
.sm-section-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--sm-text);
    margin: 0;
}

.sm-section-sub {
    font-size: 0.86rem;
    color: var(--sm-text-muted);
    margin: 0.25rem 0 0 0;
    line-height: 1.5;
}

/* Feature Header Card */
.sm-feature-header {
    background: linear-gradient(135deg, #FFFFFF 0%, #EFF4E9 55%, #F7F0E0 100%);
    border: 1px solid var(--sm-border);
    border-radius: 18px;
    padding: 1.4rem 1.7rem;
    box-shadow: var(--sm-shadow-sm);
    margin-bottom: 1.3rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.2rem;
    flex-wrap: wrap;
}

.sm-feature-header-left {
    display: flex;
    align-items: center;
    gap: 1rem;
}

.sm-icon-badge {
    width: 52px;
    height: 52px;
    border-radius: 15px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 1.55rem;
    color: #FFFFFF;
    box-shadow: 0 8px 18px rgba(24, 61, 53, 0.25);
    flex-shrink: 0;
}

.sm-feature-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.5rem;
    font-weight: 800;
    color: #1E2A25;
    margin: 0;
    line-height: 1.2;
}

.sm-feature-desc {
    font-size: 0.92rem;
    color: #45564F;
    margin: 0.3rem 0 0 0;
    line-height: 1.5;
    max-width: 640px;
}

.sm-tag-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.3rem 0.78rem;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    color: #2C5B4B;
    background: rgba(57, 122, 101, 0.10);
    border: 1px solid rgba(57, 122, 101, 0.25);
    white-space: nowrap;
}

/* Metric & Dashboard Feature Cards */
.sm-metric-card {
    background: var(--sm-surface);
    border: 1px solid var(--sm-border);
    border-radius: var(--sm-radius-md);
    padding: 1rem 1.15rem;
    box-shadow: var(--sm-shadow-sm);
    height: 100%;
}

.sm-metric-label {
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--sm-text-subtle);
    margin-bottom: 0.3rem;
}

.sm-metric-value {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.3rem;
    font-weight: 800;
    color: var(--sm-text);
    margin-bottom: 0.18rem;
}

.sm-metric-value.sm-metric-ok {
    color: var(--sm-success);
}

.sm-metric-value.sm-metric-warn {
    color: var(--sm-warning);
}

.sm-metric-note {
    font-size: 0.8rem;
    color: var(--sm-text-muted);
    margin: 0;
    line-height: 1.45;
}

.sm-feature-card {
    background: var(--sm-surface);
    border: 1px solid var(--sm-border);
    border-radius: var(--sm-radius-lg);
    padding: 1.3rem 1.3rem 1.05rem 1.3rem;
    box-shadow: var(--sm-shadow-sm);
    transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
    margin-bottom: 0.6rem;
    height: 100%;
    display: flex;
    flex-direction: column;
}

.sm-feature-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--sm-shadow-md);
    border-color: #B9CDB4;
}

.sm-card-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.8rem;
}

.sm-card-icon {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 1.25rem;
    color: #FFFFFF;
}

.sm-card-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.08rem;
    font-weight: 700;
    color: #1E2A25;
    margin: 0 0 0.3rem 0;
}

.sm-card-desc {
    font-size: 0.87rem;
    line-height: 1.55;
    color: #45564F;
    margin: 0;
    flex-grow: 1;
}

.sm-card-foot {
    margin-top: 0.9rem;
}

/* Workspace Panels (Input & Output) */
.sm-panel-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    padding-bottom: 0.6rem;
    margin-bottom: 0.85rem;
    border-bottom: 1px solid rgba(168, 184, 150, 0.35);
}

.sm-panel-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #1E2A25;
    margin: 0;
}

.sm-panel-sub {
    font-size: 0.76rem;
    color: var(--sm-text-subtle);
    white-space: nowrap;
}

/* Styled Streamlit bordered containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255, 255, 255, 0.97);
    border: 1px solid var(--sm-border);
    border-radius: 16px;
    box-shadow: var(--sm-shadow-sm);
    padding: 0.9rem 1rem 0.4rem 1rem;
}

/* Primary action buttons in main workspace */
section[data-testid="stMain"] div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #183D35 0%, #397A65 100%);
    color: #FFFFFF;
    border: none;
    border-radius: 11px;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
    font-size: 0.95rem;
    box-shadow: 0 6px 16px rgba(24, 61, 53, 0.22);
    transition: filter 0.15s ease, transform 0.15s ease, box-shadow 0.15s ease;
}

section[data-testid="stMain"] div.stButton > button[kind="primary"]:hover {
    filter: brightness(1.06);
    transform: translateY(-1px);
    box-shadow: 0 10px 22px rgba(24, 61, 53, 0.30);
}

section[data-testid="stMain"] div.stButton > button[kind="secondary"] {
    border-radius: 11px;
    border: 1px solid var(--sm-border-strong);
    background: #FFFFFF;
    color: #2C5B4B;
    font-weight: 600;
    transition: background 0.15s ease, border-color 0.15s ease;
}

section[data-testid="stMain"] div.stButton > button[kind="secondary"]:hover {
    background: #EFF4E9;
    border-color: #397A65;
}

/* File uploader */
section[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] {
    border: 1.5px dashed rgba(57, 122, 101, 0.40);
    border-radius: 14px;
    background: var(--sm-gradient-soft);
    padding: 1.1rem 1rem;
    transition: border-color 0.15s ease, background 0.15s ease;
}

section[data-testid="stMain"] [data-testid="stFileUploaderDropzone"]:hover {
    border-color: #397A65;
    background: linear-gradient(135deg, rgba(57, 122, 101, 0.08) 0%, rgba(233, 223, 200, 0.20) 100%);
}

section[data-testid="stMain"] [data-testid="stFileUploaderDropzone"] button {
    border-radius: 9px;
}

/* Form controls polish */
.stTextArea textarea, .stTextInput input {
    border-radius: 10px !important;
    border-color: var(--sm-border) !important;
    background-color: #FFFFFF !important;
}

.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: #397A65 !important;
    box-shadow: 0 0 0 3px rgba(57, 122, 101, 0.14) !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    border-radius: 10px !important;
    border-color: var(--sm-border) !important;
    background-color: #FFFFFF !important;
    font-size: 0.92rem;
}

.stSelectbox div[data-baseweb="select"] > div:hover {
    border-color: var(--sm-border-strong) !important;
}

.stCheckbox label, .stRadio label {
    font-size: 0.9rem;
    color: var(--sm-text-muted);
}

.stSlider [data-testid="stTickBar"] {
    padding-top: 0.35rem;
}

/* Checked checkbox / radio accents */
section[data-testid="stMain"] [data-testid="stCheckbox"] svg,
section[data-testid="stMain"] [data-testid="stRadio"] svg {
    color: var(--sm-primary);
}

/* Expanders */
.stExpander {
    border: 1px solid var(--sm-border) !important;
    border-radius: 12px !important;
    background: #FAF7EE !important;
}

.stExpander details summary {
    font-weight: 600;
    font-size: 0.88rem;
}

/* Streamlit alerts — rounded, softer */
.stAlert {
    border-radius: 12px;
    font-size: 0.9rem;
}

/* Output state cards */
.sm-output-empty {
    border: 1.5px dashed rgba(57, 122, 101, 0.35);
    background: var(--sm-gradient-soft);
    border-radius: 14px;
    padding: 2rem 1.4rem;
    text-align: center;
}

.sm-output-empty-icon {
    font-size: 1.9rem;
    margin-bottom: 0.55rem;
}

.sm-output-empty-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.02rem;
    font-weight: 700;
    color: #1E3A2F;
    margin: 0 0 0.35rem 0;
}

.sm-output-empty-text {
    font-size: 0.88rem;
    color: #45564F;
    line-height: 1.55;
    max-width: 460px;
    margin: 0 auto;
}

.sm-output-pending {
    border: 1px solid rgba(154, 107, 31, 0.35);
    background: linear-gradient(135deg, rgba(233, 223, 200, 0.55) 0%, rgba(239, 244, 233, 0.75) 100%);
    border-radius: 14px;
    padding: 1.2rem 1.3rem;
    margin-bottom: 0.85rem;
}

.sm-output-pending-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    background: rgba(154, 107, 31, 0.14);
    color: #6E4E15;
    border: 1px solid rgba(154, 107, 31, 0.38);
    padding: 0.2rem 0.65rem;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 700;
    margin-bottom: 0.6rem;
}

.sm-output-pending-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.02rem;
    font-weight: 700;
    color: #1E2A25;
    margin: 0 0 0.3rem 0;
}

.sm-output-pending-text {
    font-size: 0.88rem;
    color: #33453D;
    line-height: 1.55;
    margin: 0;
}

.sm-output-error {
    border: 1px solid rgba(168, 67, 47, 0.32);
    background: linear-gradient(135deg, rgba(233, 223, 200, 0.45) 0%, rgba(248, 235, 228, 0.65) 100%);
    border-radius: 14px;
    padding: 1.2rem 1.3rem;
}

.sm-output-error-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    background: rgba(168, 67, 47, 0.10);
    color: #7E3323;
    border: 1px solid rgba(168, 67, 47, 0.32);
    padding: 0.2rem 0.65rem;
    border-radius: 999px;
    font-size: 0.73rem;
    font-weight: 700;
    margin-bottom: 0.6rem;
}

.sm-output-error-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.02rem;
    font-weight: 700;
    color: #1E2A25;
    margin: 0 0 0.3rem 0;
}

.sm-output-error-text {
    font-size: 0.88rem;
    color: #33453D;
    line-height: 1.55;
    margin: 0;
}

/* Success output card */
.sm-output-success-meta {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.5rem 0.8rem;
    border-radius: 10px;
    background: rgba(57, 122, 101, 0.09);
    border: 1px solid rgba(57, 122, 101, 0.24);
    font-size: 0.8rem;
    color: #1E4A3B;
    margin-bottom: 0.8rem;
    font-weight: 500;
}

/* Generated markdown content polish */
section[data-testid="stMain"] .stMarkdown h1, section[data-testid="stMain"] .stMarkdown h2,
section[data-testid="stMain"] .stMarkdown h3, section[data-testid="stMain"] .stMarkdown h4 {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #1E2A25;
    margin-top: 1.1em;
    margin-bottom: 0.45em;
}

section[data-testid="stMain"] .stMarkdown h2 {
    font-size: 1.15rem;
    padding-bottom: 0.3em;
    border-bottom: 1px solid var(--sm-border);
}

section[data-testid="stMain"] .stMarkdown h3 { font-size: 1.02rem; }
section[data-testid="stMain"] .stMarkdown h4 { font-size: 0.95rem; }

section[data-testid="stMain"] .stMarkdown p { margin: 0.55em 0; }

section[data-testid="stMain"] .stMarkdown ul, section[data-testid="stMain"] .stMarkdown ol {
    padding-left: 1.4em;
    margin: 0.5em 0;
}

section[data-testid="stMain"] .stMarkdown li { margin: 0.25em 0; }

section[data-testid="stMain"] .stMarkdown table {
    border-collapse: collapse;
    width: 100%;
    margin: 0.8em 0;
    font-size: 0.88rem;
}

section[data-testid="stMain"] .stMarkdown th, section[data-testid="stMain"] .stMarkdown td {
    border: 1px solid var(--sm-border);
    padding: 0.45em 0.7em;
    text-align: left;
}

section[data-testid="stMain"] .stMarkdown th {
    background: #EFF4E9;
    font-weight: 600;
    color: #1E3A2F;
}

section[data-testid="stMain"] .stMarkdown code {
    background: #EFF4E9;
    border-radius: 5px;
    padding: 0.1em 0.35em;
    font-size: 0.85em;
    color: #2C5B4B;
}

section[data-testid="stMain"] .stMarkdown pre {
    background: #183D35;
    color: #F0EBDF;
    border-radius: 10px;
    padding: 0.9rem 1.1rem;
    overflow-x: auto;
}

section[data-testid="stMain"] .stMarkdown pre code {
    background: transparent;
    color: inherit;
    padding: 0;
}

section[data-testid="stMain"] .stMarkdown blockquote {
    border-left: 3px solid #397A65;
    margin: 0.8em 0;
    padding: 0.2em 0 0.2em 1em;
    color: var(--sm-text-muted);
}

/* Horizontal rule */
section[data-testid="stMain"] hr {
    border: none;
    border-top: 1px solid var(--sm-border);
    margin: 1.2rem 0;
}

.sm-meta-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
    gap: 0.6rem;
    margin-top: 0.8rem;
}

.sm-meta-item {
    background: #FFFFFF;
    border: 1px solid rgba(168, 184, 150, 0.30);
    border-radius: 10px;
    padding: 0.6rem 0.75rem;
}

.sm-meta-key {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--sm-text-subtle);
    font-weight: 600;
}

.sm-meta-val {
    font-size: 0.88rem;
    font-weight: 700;
    color: #1E2A25;
    margin-top: 0.15rem;
    word-break: break-word;
}

/* Uploaded document metadata badge */
.sm-upload-meta {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    flex-wrap: wrap;
    background: var(--sm-gradient-soft);
    border: 1px solid var(--sm-border);
    border-radius: 11px;
    padding: 0.6rem 0.85rem;
    margin: 0.45rem 0 0.6rem 0;
}

.sm-upload-name {
    font-weight: 600;
    font-size: 0.88rem;
    color: #1E3A2F;
    word-break: break-word;
}

.sm-upload-size {
    font-size: 0.78rem;
    font-weight: 600;
    color: #2C5B4B;
    background: rgba(57, 122, 101, 0.10);
    border: 1px solid rgba(57, 122, 101, 0.25);
    border-radius: 999px;
    padding: 0.16rem 0.58rem;
    white-space: nowrap;
}

/* Dashboard info cards */
.sm-info-card {
    background: var(--sm-surface);
    border: 1px solid var(--sm-border);
    border-radius: var(--sm-radius-lg);
    padding: 1.25rem 1.35rem;
    box-shadow: var(--sm-shadow-sm);
    height: 100%;
}

.sm-info-card ul {
    margin: 0.4rem 0 0 0;
    padding-left: 1.2em;
    font-size: 0.88rem;
    color: var(--sm-text-muted);
    line-height: 1.6;
}

.sm-info-card li { margin: 0.3em 0; }

.sm-tip-item {
    display: flex;
    gap: 0.6rem;
    align-items: flex-start;
    padding: 0.55rem 0;
    border-bottom: 1px solid rgba(168, 184, 150, 0.30);
}

.sm-tip-item:last-child { border-bottom: none; }

.sm-tip-num {
    flex-shrink: 0;
    width: 24px;
    height: 24px;
    border-radius: 8px;
    background: rgba(57, 122, 101, 0.10);
    color: #2C5B4B;
    font-size: 0.76rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-top: 0.1rem;
}

.sm-tip-text {
    font-size: 0.88rem;
    color: var(--sm-text-muted);
    line-height: 1.5;
    margin: 0;
}

.sm-tip-text strong { color: var(--sm-text); }

/* Responsive adjustments */
@media (max-width: 768px) {
    .block-container {
        padding-top: 1.1rem;
        padding-left: 0.9rem;
        padding-right: 0.9rem;
    }

    .sm-hero-banner {
        padding: 1.4rem 1.25rem;
        border-radius: 16px;
    }

    .sm-feature-header {
        padding: 1.1rem 1.15rem;
    }

    .sm-feature-title {
        font-size: 1.25rem;
    }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        padding: 0.7rem 0.75rem 0.3rem 0.75rem;
    }
}

@media (max-width: 480px) {
    .sm-panel-header {
        flex-direction: column;
        align-items: flex-start;
    }

    .sm-panel-sub {
        white-space: normal;
    }
}
</style>
"""


def inject_global_styles() -> None:
    """Inject StudyMate AI custom CSS theme into the Streamlit page."""
    st.html(_THEME_CSS)
