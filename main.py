from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.inspection import router
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="BraillePrint Inspector",
    description="Intelligent Braille Quality Checker using Image Processing and Computer Vision",
    version="1.0.0"
)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "message": "Welcome to BraillePrint Inspector",
        "status": "Backend Running Successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "project": "BraillePrint Inspector"
    }
app.include_router(
    router,
    prefix="/api/inspection",
    tags=["Braille Inspection"]
)