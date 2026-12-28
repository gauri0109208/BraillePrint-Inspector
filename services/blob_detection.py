import cv2
import numpy as np
from skimage.feature import blob_log


def detect_blobs(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Crop the Braille dot region to remove unwanted text
    gray = gray[120:470, :]
    image = image[120:470, :]

    gray = cv2.GaussianBlur(gray, (7, 7), 1.5)

    # Normalize image
    gray = gray.astype(np.float32) / 255.0

    # Detect Braille dots
    blobs = blob_log(
    gray,
    min_sigma=8,
    max_sigma=22,
    num_sigma=20,
    threshold=0.05,
    overlap=0.5
)

    # Remove duplicate detections
    filtered_blobs = []

    for blob in blobs:

        y, x, sigma = blob

        # Remove very small false detections
        if sigma < 9.5:
            continue

        duplicate = False

        for existing in filtered_blobs:

            ey, ex, es = existing

            distance = np.sqrt((x - ex) ** 2 + (y - ey) ** 2)

            if distance < 20:
                duplicate = True
                break

        if not duplicate:
            filtered_blobs.append(blob)

    output = image.copy()

    for y, x, sigma in filtered_blobs:

        radius = int(sigma * np.sqrt(2))

        cv2.circle(
            output,
            (int(x), int(y)),
            radius,
            (0, 255, 0),
            2
        )

    print("Total Braille Dots Detected:", len(filtered_blobs))

    return output, filtered_blobs