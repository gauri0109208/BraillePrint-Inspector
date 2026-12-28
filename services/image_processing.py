import cv2
import os


def preprocess_image(image_path):

    # Step 1: Read Image
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read Braille image")

    # Step 2: Convert to Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 3: Apply Gaussian Blur
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Step 4: Apply Otsu Thresholding
    _, threshold = cv2.threshold(
        blurred,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    # Step 5: Morphological Operations
    kernel = cv2.getStructuringElement(
        cv2.MORPH_ELLIPSE,
        (3, 3)
    )

    processed = cv2.morphologyEx(
        threshold,
        cv2.MORPH_OPEN,
        kernel
    )

    return {
        "original": image,
        "grayscale": gray,
        "blurred": blurred,
        "threshold": threshold,
        "processed": processed
    }