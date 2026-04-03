import logging

from qdrant_client.http import models as qdrant_models
from qdrant_client.http.exceptions import UnexpectedResponse

from app.database import get_qdrant_client

logger = logging.getLogger(__name__)

_COLLECTION_NAME = "gistify_documents"
_VECTOR_SIZE = 768
_DISTANCE = qdrant_models.Distance.COSINE


async def initialize_qdrant() -> None:
    """Ensure the Qdrant collection and payload indexes exist."""
    client = get_qdrant_client()

    # 1. Check if collection already exists
    existing = await client.get_collections()
    collection_names = [c.name for c in existing.collections]

    if _COLLECTION_NAME not in collection_names:
        logger.info("Creating Qdrant collection '%s'...", _COLLECTION_NAME)
        await client.create_collection(
            collection_name=_COLLECTION_NAME,
            vectors_config=qdrant_models.VectorParams(
                size=_VECTOR_SIZE,
                distance=_DISTANCE,
                on_disk=True,
            ),
            optimizers_config=qdrant_models.OptimizersConfigDiff(
                indexing_threshold=5000,
            ),
        )
        logger.info("Collection '%s' created successfully.", _COLLECTION_NAME)
    else:
        logger.info("Collection '%s' already exists — skipping creation.", _COLLECTION_NAME)

    # 2. Create payload index on "document_id"
    try:
        await client.create_payload_index(
            collection_name=_COLLECTION_NAME,
            field_name="document_id",
            field_schema=qdrant_models.PayloadSchemaType.KEYWORD,
        )
        logger.info("Payload index 'document_id' created.")
    except UnexpectedResponse as exc:
        if exc.status_code == 400:
            logger.info("Payload index 'document_id' already exists — skipping.")
        else:
            raise

    # 3. Create payload index on "user_id"
    try:
        await client.create_payload_index(
            collection_name=_COLLECTION_NAME,
            field_name="user_id",
            field_schema=qdrant_models.PayloadSchemaType.KEYWORD,
        )
        logger.info("Payload index 'user_id' created.")
    except UnexpectedResponse as exc:
        if exc.status_code == 400:
            logger.info("Payload index 'user_id' already exists — skipping.")
        else:
            raise
