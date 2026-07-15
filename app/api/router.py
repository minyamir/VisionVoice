from fastapi import APIRouter


router = APIRouter()


@router.get("/")
async def home():

    return {
        "message":
        "VisionVoice-AI API Running"
    }


@router.get("/health")
async def health():

    return {
        "status": "healthy"
    }