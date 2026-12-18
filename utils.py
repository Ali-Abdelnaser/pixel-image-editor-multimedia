from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image


DEFAULT_IMAGE_PATH = Path("assets/default_cat.jpg")


def load_image(image_file):
    """Read an uploaded image."""
    pil_image = Image.open(
        image_file
    ).convert("RGB")

    return np.array(pil_image)


def load_default_image():
    """Read the included sample image."""
    pil_image = Image.open(
        DEFAULT_IMAGE_PATH
    ).convert("RGB")

    return np.array(pil_image)


def image_to_png(image):
    """Convert the result to PNG bytes."""
    pil_image = Image.fromarray(image)

    output_buffer = BytesIO()
    pil_image.save(
        output_buffer,
        format="PNG",
    )

    return output_buffer.getvalue()


def get_image_details(image):
    """Return width, height, and channels."""
    height, width = image.shape[:2]

    if image.ndim == 2:
        channels = 1
    else:
        channels = image.shape[2]

    return {
        "width": width,
        "height": height,
        "channels": channels,
        "pixels": width * height,
    }
