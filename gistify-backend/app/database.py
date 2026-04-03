import logging
from typing import Optional

import motor.motor_asyncio
from qdrant_client import AsyncQdrantClient

from app.config import settings

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# MongoDB
# ---------------------------------------------------------------------------

_mongo_client: Optional[motor.motor_asyncio.AsyncIOMotorClient] = None
db = None

users_collection = None
documents_collection = None
summaries_collection = None
chats_collection = None


async def connect_to_mongo() -> None:
    global _mongo_client, db
    global users_collection, documents_collection, summaries_collection, chats_collection

    logger.info("Connecting to MongoDB...")
    _mongo_client = motor.motor_asyncio.AsyncIOMotorClient(settings.MONGODB_URL)
    db = _mongo_client[settings.MONGODB_DB_NAME]

    users_collection = db["users"]
    documents_collection = db["documents"]
    summaries_collection = db["summaries"]
    chats_collection = db["chats"]

    # Verify connectivity
    await _mongo_client.admin.command("ping")
    logger.info("Connected to MongoDB database: %s", settings.MONGODB_DB_NAME)


async def close_mongo_connection() -> None:
    global _mongo_client
    if _mongo_client is not None:
        _mongo_client.close()
        logger.info("MongoDB connection closed.")


# ---------------------------------------------------------------------------
# Qdrant
# ---------------------------------------------------------------------------

qdrant_client: Optional[AsyncQdrantClient] = None


def get_qdrant_client() -> AsyncQdrantClient:
    global qdrant_client
    if qdrant_client is None:
        qdrant_client = AsyncQdrantClient(
            url=settings.QDRANT_URL,
            api_key=settings.QDRANT_API_KEY,
        )
    return qdrant_client
