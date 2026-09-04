from fastapi import APIRouter

from app.api.routes import command
from app.api.routes import vision


router = APIRouter(
    prefix="/api"
)


# ==========================================================
# COMMAND ROUTE
# ==========================================================

router.include_router(
    command.router
)


# ==========================================================
# VISION ROUTE
# ==========================================================

router.include_router(
    vision.router
)