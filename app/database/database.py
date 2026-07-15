from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings
from app.core.logger import log


client = None
database = None


async def connect_database():

    global client
    global database

    try:

        client = AsyncIOMotorClient(
            settings.MONGO_URI
        )

        database = client[
            settings.DATABASE_NAME
        ]

        await client.admin.command(
            "ping"
        )

        log.info(
            "MongoDB connected successfully"
        )


    except Exception as e:

        log.error(
            f"MongoDB connection failed: {e}"
        )

        raise



async def close_database():

    global client

    if client:
        client.close()

        log.info(
            "MongoDB disconnected"
        )