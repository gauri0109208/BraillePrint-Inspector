import cv2
import glob
import os

from services.image_processing import preprocess_image
from services.dot_detection import detect_dots


# Step 1: Find uploaded images
image_files = (
    glob.glob("uploads/*.png")
    + glob.glob("uploads/*.jpg")
    + glob.glob("uploads/*.jpeg")
)

if not image_files:
    print("No images found!")
    exit()

# Step 2: Select latest image
image_path = max(image_files, key=os.path.getmtime)

print("Processing:", image_path)


# Step 3: Preprocess image
results = preprocess_image(image_path)

processed_image = results["processed"]


# Step 4: Detect Braille dots
detected_dots = detect_dots(processed_image)


# Step 5: Draw detected coordinates
original = results["original"].copy()

for dot in detected_dots:

    x = dot["x"]
    y = dot["y"]

    cv2.circle(original, (x, y), 10, (0, 255, 0), 2)

    cv2.putText(
        original,
        f"({x},{y})",
        (x + 10, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.4,
        (0, 255, 0),
        1
    )


# Step 6: Display output
cv2.imshow("Detected Braille Dots", original)

cv2.waitKey(0)
cv2.destroyAllWindows()