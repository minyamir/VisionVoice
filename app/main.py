from fastapi import FastAPI

from app.api.router import router


app = FastAPI(
    title="VisionVoice-AI",
    description="Voice Assistant for Blind and Visually Impaired Users",
    version="1.0.0"
)


# ==========================================================
# API ROUTES
# ==========================================================

app.include_router(
    router
)


# ==========================================================
# ROOT
# ==========================================================

@app.get("/")
def root():

    return {
        "success": True,
        "message": "VisionVoice-AI API is running."
    }