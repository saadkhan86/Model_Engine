from engine.models.connection_model import connection_model
from engine.utils.to_object_id import to_object_id
from engine.schemas.connection_schema import Return
from pydantic import ValidationError
from loguru import logger


class ConnectionRepo:
    BASE_FILTER = {
        "status": "connected",
        "is_active": True,
        "soft_delete": False,
        "type": {"$ne": "pending"},
        "config": {"$ne": None}
    }

    def __init__(self):
        self.connection_model = connection_model

    def get_all_active_connections(self):
        results = []
        for doc in self.connection_model.find(self.BASE_FILTER):
            try:
                results.append(Return.model_validate(doc))
            except ValidationError as e:
                logger.warning(f"Skipping invalid connection doc {doc.get('_id')}: {e}")
        return results

    def get_connection_by_shop_id(self, shop_id: str):
        doc = self.connection_model.find_one({
            "shop_id": to_object_id(shop_id),
            **self.BASE_FILTER
        })
        if not doc:
            return None
        return Return.model_validate(doc)

    def get_connection_by_id(self, connection_id: str):
        doc = self.connection_model.find_one({
            "_id": to_object_id(connection_id),
            **self.BASE_FILTER
        })
        if not doc:
            return None
        return Return.model_validate(doc)