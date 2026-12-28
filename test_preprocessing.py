import cv2
import glob
import os

from services.image_processing import preprocess_image

# Automatically find uploaded images
image_files = glob.glob("uploads/*.png") + glob.glob("uploads/*.jpg")

if not image_files:
    print("No images found in uploads folder!")
    exit()

# Select latest uploaded image
image_path = max(image_files, key=os.path.getmtime)

print("Processing Image:", image_path)

# Apply preprocessing
results = preprocess_image(image_path)

# Display results
cv2.imshow("Original Image", results["original"])
cv2.imshow("Grayscale Image", results["grayscale"])
cv2.imshow("Gaussian Blur", results["blurred"])
cv2.imshow("Otsu Threshold", results["threshold"])
cv2.imshow("Processed Image", results["processed"])

print("Image preprocessing completed successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()