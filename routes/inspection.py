from fastapi import APIRouter, UploadFile, File, HTTPException , Form
import os
import uuid
from services.blob_detection import detect_blobs
from services.braille_recognition import recognize_braille
from services.quality_inspection import inspect_quality
import cv2

router = APIRouter()

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_braille_image(
    file: UploadFile = File(...),
    expected_word: str = Form(...)
):

    # Check image format
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(
            status_code=400,
            detail="Only JPG and PNG images are allowed"
        )
    # Validate expected word
    if not expected_word.strip().isalpha():
            raise HTTPException(
            status_code=400,
            detail="Expected word must contain only English letters"
    )
    # Read image
    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded image is empty"
        )

    # Generate unique filename
    extension = ".jpg" if file.content_type == "image/jpeg" else ".png"
    filename = str(uuid.uuid4()) + extension

    filepath = os.path.join(UPLOAD_DIR, filename)

    # Save image
    with open(filepath, "wb") as image:
        image.write(contents)

# Detect Braille dots
    output, blobs = detect_blobs(filepath)
    # Save processed image
    processed_filename = "processed_" + filename
    processed_filepath = os.path.join(UPLOAD_DIR, processed_filename)

    cv2.imwrite(processed_filepath, output)

    # Recognize Braille text
    recognized_text, cell_results = recognize_braille(
    blobs,
    expected_word
)

    # Inspect Braille quality
    quality_report = inspect_quality(
    recognized_text,
    expected_word
)
    

    return {
        "message": "Braille inspection completed successfully",
        "filename": filename,
        "processed_image": processed_filename,
        "processed_image_url": f"http://127.0.0.1:8000/uploads/{processed_filename}",
        "detected_dots": len(blobs),
        "recognized_text": recognized_text,
        "cell_inspection_results": cell_results,
        "quality_report": quality_report,
        "status": "Success"
    }