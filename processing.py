import cv2
import numpy as np


def to_grayscale(image):
    """Convert an RGB image to grayscale."""
    return cv2.cvtColor(
        image,
        cv2.COLOR_RGB2GRAY,
    )


def blur_image(image, strength):
    """Blur the image with a Gaussian filter."""
    kernel_size = (strength * 2) + 1

    return cv2.GaussianBlur(
        image,
        (kernel_size, kernel_size),
        0,
    )


def sharpen_image(image, strength=1):
    """Increase image details."""
    blurred_image = cv2.GaussianBlur(
        image,
        (0, 0),
        1.2,
    )
    amount = 0.25 * strength

    return cv2.addWeighted(
        image,
        1.0 + amount,
        blurred_image,
        -amount,
        0,
    )


def detect_edges(image, low_threshold, high_threshold):
    """Find edges with the Canny algorithm."""
    gray_image = to_grayscale(image)

    return cv2.Canny(
        gray_image,
        low_threshold,
        high_threshold,
    )


def adjust_brightness_contrast(image, brightness, contrast):
    """Change brightness and contrast."""
    float_image = image.astype(np.float32)
    result = (float_image * contrast) + brightness

    return np.clip(
        result,
        0,
        255,
    ).astype(np.uint8)


def adjust_saturation(image, saturation):
    """Change color intensity."""
    hsv_image = cv2.cvtColor(
        image,
        cv2.COLOR_RGB2HSV,
    ).astype(np.float32)

    hsv_image[:, :, 1] *= saturation
    hsv_image[:, :, 1] = np.clip(
        hsv_image[:, :, 1],
        0,
        255,
    )

    return cv2.cvtColor(
        hsv_image.astype(np.uint8),
        cv2.COLOR_HSV2RGB,
    )


def apply_threshold(image, threshold_value):
    """Convert the image to black and white."""
    gray_image = to_grayscale(image)

    _, result = cv2.threshold(
        gray_image,
        threshold_value,
        255,
        cv2.THRESH_BINARY,
    )

    return result


def apply_sepia(image):
    """Apply a sepia color matrix."""
    sepia_matrix = np.array(
        [
            [0.393, 0.769, 0.189],
            [0.349, 0.686, 0.168],
            [0.272, 0.534, 0.131],
        ]
    )

    result = cv2.transform(
        image,
        sepia_matrix,
    )

    return np.clip(
        result,
        0,
        255,
    ).astype(np.uint8)


def apply_filter(image, filter_name):
    """Apply one preset filter."""
    if filter_name == "Grayscale":
        return to_grayscale(image)

    if filter_name == "Warm":
        result = image.astype(np.int16)
        result[:, :, 0] += 22
        result[:, :, 2] -= 12

        return np.clip(
            result,
            0,
            255,
        ).astype(np.uint8)

    if filter_name == "Cool":
        result = image.astype(np.int16)
        result[:, :, 0] -= 12
        result[:, :, 2] += 22

        return np.clip(
            result,
            0,
            255,
        ).astype(np.uint8)

    if filter_name == "Sepia":
        return apply_sepia(image)

    if filter_name == "Vintage":
        sepia_image = apply_sepia(image)

        result = cv2.addWeighted(
            image,
            0.35,
            sepia_image,
            0.65,
            0,
        )

        height, width = image.shape[:2]

        x_kernel = cv2.getGaussianKernel(
            width,
            width / 2,
        )
        y_kernel = cv2.getGaussianKernel(
            height,
            height / 2,
        )

        vignette = y_kernel @ x_kernel.T
        vignette = vignette / vignette.max()
        vignette = 0.55 + (0.45 * vignette)

        return np.clip(
            result * vignette[:, :, None],
            0,
            255,
        ).astype(np.uint8)

    return image.copy()


def rotate_image(image, angle):
    """Rotate the image around its center."""
    height, width = image.shape[:2]
    center = (width // 2, height // 2)

    rotation_matrix = cv2.getRotationMatrix2D(
        center,
        angle,
        1.0,
    )

    return cv2.warpAffine(
        image,
        rotation_matrix,
        (width, height),
    )


def flip_image(image, direction):
    """Flip the image in one direction."""
    flip_codes = {
        "Horizontal": 1,
        "Vertical": 0,
        "Both": -1,
    }

    return cv2.flip(
        image,
        flip_codes[direction],
    )


def crop_image(image, crop_percent):
    """Crop the center of the image."""
    height, width = image.shape[:2]

    crop_width = int(width * crop_percent / 100)
    crop_height = int(height * crop_percent / 100)

    start_x = (width - crop_width) // 2
    start_y = (height - crop_height) // 2

    end_x = start_x + crop_width
    end_y = start_y + crop_height

    return image[
        start_y:end_y,
        start_x:end_x,
    ]


def resize_by_percent(image, resize_percent):
    """Resize the image by a percentage."""
    height, width = image.shape[:2]

    new_width = max(
        1,
        int(width * resize_percent / 100),
    )
    new_height = max(
        1,
        int(height * resize_percent / 100),
    )

    return cv2.resize(
        image,
        (new_width, new_height),
        interpolation=cv2.INTER_AREA,
    )
