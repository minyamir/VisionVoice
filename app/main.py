from fastapi import FastAPI

from app.config import settings
from app.api.router import router

from app.database.database import (
    connect_database,
    close_database
)

from app.core.logger import log



app = FastAPI(

    title=settings.APP_NAME,

    version=settings.APP_VERSION

)



@app.on_event("startup")
async def startup():

    log.info(
        "Starting VisionVoice-AI"
    )

    await connect_database()



@app.on_event("shutdown")
async def shutdown():

    await close_database()



app.include_router(
    router
)