import streamlit as st


CUSTOM_CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

    :root {
        --page: #f5f6fa;
        --surface: #ffffff;
        --surface-soft: #fafaff;
        --primary: #6847e8;
        --primary-dark: #5233cf;
        --primary-soft: #f0ecff;
        --text: #1f2633;
        --text-soft: #667085;
        --border: #e2e4eb;
        --border-strong: #d4d7e2;
        --success: #16a36a;
        --shadow: 0 16px 44px rgba(35, 27, 76, 0.08);
    }

    .stApp {
        color: var(--text);
        background: var(--page);
        font-family: "DM Sans", sans-serif;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"],
    #MainMenu,
    footer {
        visibility: hidden;
    }

    .block-container {
        max-width: 1480px;
        padding-top: 1.25rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        color: var(--text);
        font-family: "Plus Jakarta Sans", sans-serif;
    }

    p, label {
        color: var(--text);
    }

    .app-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1.25rem;
        min-height: 112px;
        padding: 1.25rem 1.55rem;
        margin-bottom: 1.25rem;
        border: 1px solid var(--border);
        border-radius: 22px;
        background: var(--surface);
        box-shadow: var(--shadow);
        animation: enter-down 0.45s ease both;
    }

    .brand-area {
        display: flex;
        align-items: center;
        gap: 1rem;
    }

    .brand-icon {
        position: relative;
        display: grid;
        place-items: center;
        flex: 0 0 auto;
        width: 70px;
        height: 70px;
        border-radius: 20px;
        background: linear-gradient(145deg, #7657f1, #5233cf);
        box-shadow: 0 13px 28px rgba(104, 71, 232, 0.24);
    }

    .camera-body {
        position: relative;
        width: 40px;
        height: 29px;
        border-radius: 8px;
        background: white;
    }

    .camera-body::before {
        content: "";
        position: absolute;
        left: 7px;
        top: -6px;
        width: 15px;
        height: 7px;
        border-radius: 4px 4px 1px 1px;
        background: white;
    }

    .camera-body::after {
        content: "";
        position: absolute;
        left: 13px;
        top: 7px;
        width: 13px;
        height: 13px;
        border: 4px solid #6847e8;
        border-radius: 50%;
        background: #d9d0ff;
    }

    .brand-copy h1 {
        margin: 0;
        font-size: clamp(1.8rem, 3vw, 2.7rem);
        line-height: 1.05;
        letter-spacing: -0.035em;
    }

    .brand-copy p {
        margin: 0.45rem 0 0;
        color: var(--text-soft);
        font-size: 0.98rem;
        font-weight: 500;
    }

    .header-status {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.55rem 0.75rem;
        border: 1px solid #dbece5;
        border-radius: 999px;
        color: #187a54;
        background: #f3fbf7;
        font-size: 0.78rem;
        font-weight: 700;
    }

    .header-status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: var(--success);
    }

    div[data-testid="stHorizontalBlock"]:has(.control-panel-marker) {
        align-items: stretch;
    }

    div[data-testid="stVerticalBlock"]:has(.control-panel-marker) {
        height: 100%;
        min-height: 680px;
        padding: 1rem;
        border: 1px solid var(--border);
        border-radius: 20px;
        background: var(--surface);
        box-shadow: var(--shadow);
        animation: enter-up 0.48s 0.05s ease both;
    }

    div[data-testid="stVerticalBlock"]:has(.editor-panel-marker) {
        min-width: 0;
        padding: 1rem;
        border: 1px solid var(--border);
        border-radius: 20px;
        background: var(--surface);
        box-shadow: var(--shadow);
        animation: enter-up 0.48s 0.1s ease both;
    }

    .control-panel-marker,
    .editor-panel-marker,
    .adjustment-marker,
    .action-buttons-marker {
        display: none;
    }

    .action-heading {
        display: flex;
        align-items: center;
        gap: 0.65rem;
        min-height: 54px;
        padding: 0.8rem 0.9rem;
        margin-bottom: 0.65rem;
        border-radius: 14px;
        color: white;
        background: var(--primary);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: 0.94rem;
        font-weight: 800;
        box-shadow: 0 10px 22px rgba(104, 71, 232, 0.20);
    }

    .tool-icon {
        display: grid;
        place-items: center;
        width: 28px;
        height: 28px;
        border-radius: 8px;
        background: rgba(255, 255, 255, 0.17);
    }

    [data-testid="stRadio"] > div {
        gap: 0.2rem;
    }

    [data-testid="stRadio"] label {
        min-height: 44px;
        padding: 0.48rem 0.55rem;
        border: 1px solid transparent;
        border-radius: 11px;
        color: var(--text);
        font-weight: 600;
        transition: background 0.18s ease, border-color 0.18s ease;
    }

    [data-testid="stRadio"] label p {
        color: var(--text) !important;
        font-size: 0.92rem;
    }

    [data-testid="stRadio"] label:hover {
        background: var(--surface-soft);
        border-color: var(--border);
    }

    [data-testid="stRadio"] label:has(input:checked) {
        background: var(--primary-soft);
        border-color: #d9d0ff;
    }

    [data-testid="stRadio"] label:has(input:checked) p {
        color: var(--primary-dark) !important;
        font-weight: 700;
    }

    [data-testid="stRadio"] [data-baseweb="radio"] > div:first-child {
        border-color: #aab0bf;
    }

    [data-testid="stRadio"] [aria-checked="true"] > div:first-child {
        background: var(--primary);
        border-color: var(--primary);
        box-shadow: 0 0 0 3px rgba(104, 71, 232, 0.12);
    }

    [data-testid="stFileUploader"] label p {
        color: var(--text) !important;
        font-weight: 700;
    }

    [data-testid="stFileUploaderDropzone"] {
        min-height: 108px;
        border: 1.5px dashed #b8abdF;
        border-radius: 16px;
        background: var(--surface-soft);
        transition: border-color 0.18s ease, background 0.18s ease;
    }

    [data-testid="stFileUploaderDropzone"]:hover {
        border-color: var(--primary);
        background: var(--primary-soft);
    }

    [data-testid="stFileUploaderDropzone"] div,
    [data-testid="stFileUploaderDropzone"] span,
    [data-testid="stFileUploaderDropzone"] small {
        color: var(--text-soft) !important;
    }

    [data-testid="stFileUploaderDropzone"] button,
    [data-testid="stBaseButton-secondary"] {
        min-height: 40px;
        color: var(--primary-dark);
        background: white;
        border: 1px solid #cfc6ec;
        border-radius: 10px;
        font-weight: 700;
    }

    [data-testid="stFileUploaderDropzone"] svg {
        color: var(--primary);
        fill: var(--primary);
    }

    .source-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
        padding: 0.2rem 0.15rem 0.7rem;
    }

    .source-label {
        color: var(--text-soft);
        font-size: 0.78rem;
        font-weight: 600;
    }

    .source-badges {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        flex-wrap: wrap;
        gap: 0.4rem;
    }

    .source-badge {
        padding: 0.3rem 0.6rem;
        border-radius: 999px;
        color: var(--primary-dark);
        background: var(--primary-soft);
        font-size: 0.7rem;
        font-weight: 800;
    }

    .image-title {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        min-height: 48px;
        padding: 0.7rem 0.9rem;
        margin-bottom: -0.4rem;
        color: white;
        border-radius: 15px 15px 0 0;
        background: var(--primary);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: 0.9rem;
        font-weight: 800;
    }

    .image-title-icon {
        display: grid;
        place-items: center;
        width: 26px;
        height: 26px;
        border-radius: 7px;
        background: rgba(255, 255, 255, 0.16);
    }

    [data-testid="stImage"] {
        overflow: hidden;
        padding: 0.4rem;
        border: 1px solid var(--border);
        border-radius: 0 0 16px 16px;
        background: white;
        animation: image-in 0.38s ease both;
    }

    [data-testid="stImage"] img {
        min-height: 320px;
        max-height: 420px;
        border-radius: 0 0 11px 11px;
        object-fit: cover;
    }

    div[data-testid="stVerticalBlock"]:has(.adjustment-marker),
    div[data-testid="stVerticalBlock"]:has(.action-buttons-marker) {
        min-height: 124px;
        padding: 1rem;
        border: 1px solid var(--border);
        border-radius: 16px;
        background: var(--surface-soft);
    }

    .adjustment-title {
        display: flex;
        align-items: center;
        gap: 0.55rem;
        color: var(--text);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: 0.96rem;
        font-weight: 800;
    }

    .adjustment-icon {
        display: grid;
        place-items: center;
        width: 28px;
        height: 28px;
        border-radius: 8px;
        color: var(--primary-dark);
        background: var(--primary-soft);
    }

    .adjustment-help {
        margin-top: 0.35rem;
        color: var(--text-soft);
        font-size: 0.78rem;
        line-height: 1.45;
    }

    [data-testid="stSlider"] label p,
    [data-testid="stSelectbox"] label p {
        color: var(--text) !important;
        font-weight: 600;
    }

    [data-testid="stSlider"] [role="slider"] {
        background: var(--primary);
        border-color: white;
        box-shadow: 0 0 0 3px rgba(104, 71, 232, 0.12);
    }

    [data-baseweb="select"] > div {
        color: var(--text) !important;
        background: white !important;
        border-color: var(--border-strong) !important;
        border-radius: 10px !important;
    }

    [data-baseweb="select"] span,
    [data-baseweb="select"] div {
        color: var(--text) !important;
    }

    [data-testid="stButton"] button {
        min-height: 46px;
        color: var(--primary-dark);
        background: white;
        border: 1px solid #cfc6ec;
        border-radius: 11px;
        font-weight: 800;
        transition: color 0.18s ease, background 0.18s ease, transform 0.18s ease;
    }

    [data-testid="stButton"] button:hover {
        color: white;
        background: var(--primary);
        border-color: var(--primary);
        transform: translateY(-1px);
    }

    [data-testid="stDownloadButton"] button {
        min-height: 52px;
        color: white;
        background: var(--primary);
        border: 1px solid var(--primary);
        border-radius: 12px;
        font-weight: 800;
        box-shadow: 0 10px 22px rgba(104, 71, 232, 0.20);
        transition: background 0.18s ease, transform 0.18s ease;
    }

    [data-testid="stDownloadButton"] button p {
        color: white !important;
    }

    [data-testid="stDownloadButton"] button:hover {
        color: white;
        background: var(--primary-dark);
        border-color: var(--primary-dark);
        transform: translateY(-1px);
    }

    hr {
        border-color: var(--border);
    }

    @keyframes enter-down {
        from { opacity: 0; transform: translateY(-8px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes enter-up {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes image-in {
        from { opacity: 0; transform: scale(0.99); }
        to { opacity: 1; transform: scale(1); }
    }

    @media (max-width: 860px) {
        .app-header {
            min-height: 96px;
            padding: 1rem;
        }

        .brand-icon {
            width: 58px;
            height: 58px;
            border-radius: 17px;
        }

        .header-status {
            display: none;
        }

        div[data-testid="stVerticalBlock"]:has(.control-panel-marker) {
            min-height: auto;
        }

        [data-testid="stImage"] img {
            min-height: 240px;
        }
    }

    @media (max-width: 620px) {
        .block-container {
            padding-left: 0.75rem;
            padding-right: 0.75rem;
        }

        .brand-copy h1 {
            font-size: 1.65rem;
        }

        .brand-copy p {
            font-size: 0.83rem;
        }

        [data-testid="stImage"] img {
            min-height: 210px;
        }
    }

    @media (prefers-reduced-motion: reduce) {
        *,
        *::before,
        *::after {
            animation-duration: 0.001ms !important;
            animation-iteration-count: 1 !important;
            transition-duration: 0.001ms !important;
        }
    }
</style>
"""


def apply_styles():
    """Apply the final light editor design."""
    st.html(CUSTOM_CSS)


def show_header():
    """Display the compact application header."""
    st.html(
        """
<div class="app-header">
    <div class="brand-area">
        <div class="brand-icon" aria-hidden="true">
            <span class="camera-body"></span>
        </div>
        <div class="brand-copy">
            <h1>Pixel&nbsp;Image Editor</h1>
            <p>Edit, compare, and export your images with OpenCV.</p>
        </div>
    </div>
    <div class="header-status">
        <span class="header-status-dot"></span>
        Editor ready
    </div>
</div>
        """
    )


def mark_control_panel():
    """Mark the left tool panel for styling."""
    st.html('<div class="control-panel-marker"></div>')


def mark_editor_panel():
    """Mark the image editor panel for styling."""
    st.html('<div class="editor-panel-marker"></div>')


def show_action_heading():
    """Display the action list heading."""
    st.html(
        """
<div class="action-heading">
    <span class="tool-icon">✦</span>
    Image tools
</div>
        """
    )


def show_source_note(is_default, active_tool, image_details):
    """Display useful source and image information."""
    source_name = "Sample image" if is_default else "Uploaded image"
    image_size = (
        f"{image_details['width']} × "
        f"{image_details['height']} px"
    )

    st.html(
        f"""
<div class="source-row">
    <span class="source-label">Current image</span>
    <div class="source-badges">
        <span class="source-badge">{source_name}</span>
        <span class="source-badge">{image_size}</span>
        <span class="source-badge">{active_tool}</span>
    </div>
</div>
        """
    )


def show_image_title(title, icon):
    """Display a clear heading above an image."""
    st.html(
        f"""
<div class="image-title">
    <span class="image-title-icon">{icon}</span>
    <span>{title}</span>
</div>
        """
    )


def start_adjustment_panel(action, help_text):
    """Display the controls heading for the selected tool."""
    st.html(
        f"""
<div class="adjustment-marker"></div>
<div class="adjustment-title">
    <span class="adjustment-icon">⚙</span>
    <span>{action}</span>
</div>
<div class="adjustment-help">{help_text}</div>
        """
    )


def mark_action_buttons():
    """Mark the reset and undo panel for styling."""
    st.html('<div class="action-buttons-marker"></div>')
