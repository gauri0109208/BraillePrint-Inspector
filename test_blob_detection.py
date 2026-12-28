import cv2
from services.blob_detection import detect_blobs

image_path = "uploads/cea98342-76cd-4b43-9389-10d86947e8f4.png"

output, blobs = detect_blobs(image_path)

cv2.imshow("LoG Blob Detection", output)

print("\nDetected Blob Coordinates:")

for i, blob in enumerate(blobs):
    y, x, sigma = blob
    print(i + 1, ":", (int(x), int(y)))

cv2.waitKey(0)
cv2.destroyAllWindows()