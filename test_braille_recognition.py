import glob
import os
from services.quality_inspection import inspect_quality
import cv2

from services.blob_detection import detect_blobs
from services.braille_recognition import recognize_braille

images = glob.glob("uploads/*.png") + glob.glob("uploads/*.jpg")

if not images:
    print("No image found.")
else:
    image_path = max(images, key=os.path.getmtime)

    print("Testing Image:", image_path)

    output, blobs = detect_blobs(image_path)
    print("\n========== DETECTED DOT COORDINATES ==========")

for index, blob in enumerate(blobs):
    y, x, sigma = blob
    print(
    f"Dot {index + 1}: "
    f"X={x:.2f}, Y={y:.2f}, Sigma={sigma:.2f}"
)

    cv2.imshow("Braille Dot Detection", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    print("\n========== DETECTED DOT COORDINATES ==========")

for index, blob in enumerate(blobs):
    y, x, sigma = blob
    print(
        f"Dot {index + 1}: X={x:.2f}, Y={y:.2f}"
    )

print("\nTotal Detected Dots:", len(blobs))

print("\nBraille Recognition Results:")

text = recognize_braille(blobs)

print("\nFinal Recognized Text:", text)

quality_report = inspect_quality(text, "hello")

print("\n========== BRAILLE QUALITY REPORT ==========")
print("Total Cells:", quality_report["total_cells"])
print("Valid Cells:", quality_report["valid_cells"])
print("Invalid Cells:", quality_report["invalid_cells"])
print("Quality Percentage:", quality_report["quality_percentage"], "%")