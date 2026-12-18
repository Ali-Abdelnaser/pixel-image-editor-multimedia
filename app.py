import streamlit as st

from processing import (
    adjust_brightness_contrast,
    adjust_saturation,
    apply_filter,
    apply_threshold,
    blur_image,
    crop_image,
    detect_edges,
    flip_image,
    resize_by_percent,
    rotate_image,
    sharpen_image,
)
from ui import (
    apply_styles,
    mark_action_buttons,
    mark_control_panel,
    mark_editor_panel,
    show_action_heading,
    show_header,
    show_image_title,
    show_source_note,
    start_adjustment_panel,
)
from utils import (
    get_image_details,
    image_to_png,
    load_default_image,
    load_image,
)


# Tool names shown in the left panel.
DEFAULT_TOOL = "Original"

TOOLS = [
    "Original",
    "Filters",
    "Adjustments",
    "Crop & Resize",
    "Rotate & Flip",
    "Blur & Sharpen",
    "Edges & Threshold",
]

# Widget values removed when the Reset button is pressed.
CONTROL_KEYS = [
    "filter_name",
    "brightness_value",
    "contrast_value",
    "saturation_value",
    "crop_value",
    "resize_value",
    "rotation_value",
    "flip_value",
    "detail_mode",
    "detail_strength",
    "edge_mode",
    "edge_low",
    "edge_high",
    "threshold_value",
]


def prepare_state():
    """Create the values used by Reset and Undo."""
    default_values = {
        "tool": DEFAULT_TOOL,
        "active_tool": DEFAULT_TOOL,
        "previous_tool": DEFAULT_TOOL,
    }

    for key, value in default_values.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_editor():
    """Return the editor to its original state."""
    st.session_state.tool = DEFAULT_TOOL
    st.session_state.active_tool = DEFAULT_TOOL
    st.session_state.previous_tool = DEFAULT_TOOL

    for key in CONTROL_KEYS:
        st.session_state.pop(key, None)


def undo_tool():
    """Return to the previously selected tool."""
    current_tool = st.session_state.active_tool
    previous_tool = st.session_state.previous_tool

    st.session_state.tool = previous_tool
    st.session_state.active_tool = previous_tool
    st.session_state.previous_tool = current_tool


def get_input_image(uploaded_file):
    """Return the uploaded image or the sample image."""
    if uploaded_file is None:
        return load_default_image(), True

    try:
        return load_image(uploaded_file), False
    except Exception:
        st.error("The selected file is not a valid image.")
        st.stop()


def process_image(image, tool):
    """Apply the selected tool to the image."""
    if tool == "Filters":
        filter_name = st.session_state.get(
            "filter_name",
            "Natural",
        )
        return apply_filter(image, filter_name)

    if tool == "Adjustments":
        brightness = st.session_state.get(
            "brightness_value",
            0,
        )
        contrast = st.session_state.get(
            "contrast_value",
            1.0,
        )
        saturation = st.session_state.get(
            "saturation_value",
            1.0,
        )

        result = adjust_brightness_contrast(
            image,
            brightness,
            contrast,
        )
        return adjust_saturation(
            result,
            saturation,
        )

    if tool == "Crop & Resize":
        crop_percent = st.session_state.get(
            "crop_value",
            100,
        )
        resize_percent = st.session_state.get(
            "resize_value",
            100,
        )

        result = crop_image(
            image,
            crop_percent,
        )
        return resize_by_percent(
            result,
            resize_percent,
        )

    if tool == "Rotate & Flip":
        angle = st.session_state.get(
            "rotation_value",
            0,
        )
        direction = st.session_state.get(
            "flip_value",
            "None",
        )

        result = rotate_image(image, angle)

        if direction != "None":
            result = flip_image(
                result,
                direction,
            )

        return result

    if tool == "Blur & Sharpen":
        mode = st.session_state.get(
            "detail_mode",
            "Blur",
        )
        strength = st.session_state.get(
            "detail_strength",
            3,
        )

        if mode == "Sharpen":
            return sharpen_image(
                image,
                strength,
            )

        return blur_image(
            image,
            strength,
        )

    if tool == "Edges & Threshold":
        mode = st.session_state.get(
            "edge_mode",
            "Edge Detection",
        )

        if mode == "Threshold":
            threshold_value = st.session_state.get(
                "threshold_value",
                127,
            )
            return apply_threshold(
                image,
                threshold_value,
            )

        low_threshold = st.session_state.get(
            "edge_low",
            80,
        )
        high_threshold = st.session_state.get(
            "edge_high",
            160,
        )

        return detect_edges(
            image,
            low_threshold,
            high_threshold,
        )

    return image.copy()


def render_tool_controls(tool):
    """Show only the controls needed by the active tool."""
    tool_help = {
        "Original": "The original image is displayed without changes.",
        "Filters": "Choose a preset look for the image.",
        "Adjustments": "Change brightness, contrast, and color intensity.",
        "Crop & Resize": "Change the visible area and output size.",
        "Rotate & Flip": "Correct orientation or mirror the image.",
        "Blur & Sharpen": "Soften the image or increase its details.",
        "Edges & Threshold": "Create edges or black-and-white regions.",
    }

    start_adjustment_panel(
        tool,
        tool_help[tool],
    )

    if tool == "Filters":
        st.selectbox(
            "Filter preset",
            [
                "Natural",
                "Grayscale",
                "Warm",
                "Cool",
                "Sepia",
                "Vintage",
            ],
            index=0,
            key="filter_name",
        )

    elif tool == "Adjustments":
        st.slider(
            "Brightness",
            -100,
            100,
            value=0,
            key="brightness_value",
        )
        st.slider(
            "Contrast",
            0.5,
            2.0,
            value=1.0,
            step=0.1,
            key="contrast_value",
        )
        st.slider(
            "Saturation",
            0.0,
            2.0,
            value=1.0,
            step=0.1,
            key="saturation_value",
        )

    elif tool == "Crop & Resize":
        st.slider(
            "Visible image area",
            40,
            100,
            value=100,
            step=5,
            format="%d%%",
            key="crop_value",
        )
        st.slider(
            "Output size",
            25,
            150,
            value=100,
            step=5,
            format="%d%%",
            key="resize_value",
        )

    elif tool == "Rotate & Flip":
        st.slider(
            "Rotation angle",
            -180,
            180,
            value=0,
            step=15,
            key="rotation_value",
        )
        st.selectbox(
            "Flip direction",
            ["None", "Horizontal", "Vertical", "Both"],
            index=0,
            key="flip_value",
        )

    elif tool == "Blur & Sharpen":
        st.selectbox(
            "Detail mode",
            ["Blur", "Sharpen"],
            index=0,
            key="detail_mode",
        )
        st.slider(
            "Effect strength",
            1,
            10,
            value=3,
            key="detail_strength",
        )

    elif tool == "Edges & Threshold":
        edge_mode = st.selectbox(
            "Detection mode",
            ["Edge Detection", "Threshold"],
            index=0,
            key="edge_mode",
        )

        if edge_mode == "Threshold":
            st.slider(
                "Threshold value",
                0,
                255,
                value=127,
                key="threshold_value",
            )
        else:
            st.slider(
                "Low threshold",
                0,
                255,
                value=80,
                key="edge_low",
            )
            st.slider(
                "High threshold",
                0,
                255,
                value=160,
                key="edge_high",
            )


def render_image_comparison(original_image, result_image):
    """Display the original and edited images."""
    original_column, edited_column = st.columns(
        2,
        gap="medium",
    )

    with original_column:
        show_image_title("Original Image", "▧")
        st.image(
            original_image,
            width="stretch",
        )

    with edited_column:
        show_image_title("Edited Image", "✦")
        st.image(
            result_image,
            width="stretch",
            clamp=True,
        )


def main():
    """Run the Streamlit application."""
    st.set_page_config(
        page_title="Pixel Image Editor",
        page_icon="📷",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    prepare_state()
    apply_styles()
    show_header()

    control_column, editor_column = st.columns(
        [0.94, 3.38],
        gap="large",
    )

    # Left panel: tool selection and download.
    with control_column:
        mark_control_panel()
        show_action_heading()

        tool = st.radio(
            "Choose a tool",
            TOOLS,
            key="tool",
            label_visibility="collapsed",
        )

        if tool != st.session_state.active_tool:
            st.session_state.previous_tool = (
                st.session_state.active_tool
            )
            st.session_state.active_tool = tool

        st.divider()
        download_area = st.empty()

    # Main panel: upload, preview, and controls.
    with editor_column:
        mark_editor_panel()

        uploaded_file = st.file_uploader(
            "Upload a new image",
            type=["jpg", "jpeg", "png"],
        )

        original_image, is_default = get_input_image(
            uploaded_file
        )
        image_details = get_image_details(
            original_image
        )

        show_source_note(
            is_default,
            tool,
            image_details,
        )

        result_image = process_image(
            original_image,
            tool,
        )

        render_image_comparison(
            original_image,
            result_image,
        )

        st.write("")

        adjustment_column, button_column = st.columns(
            [2.55, 0.95],
            gap="medium",
        )

        with adjustment_column:
            render_tool_controls(tool)

        with button_column:
            mark_action_buttons()

            st.button(
                "Reset",
                on_click=reset_editor,
                width="stretch",
            )
            st.button(
                "Undo",
                on_click=undo_tool,
                width="stretch",
            )

    # The result is downloaded as a PNG file.
    download_area.download_button(
        label="Download Result",
        data=image_to_png(result_image),
        file_name="edited_image.png",
        mime="image/png",
        width="stretch",
    )


if __name__ == "__main__":
    main()
