from engine.models.camera_model import cameras_collection
from engine.utils.to_object_id import to_object_id
from engine.schemas.camera_schema import Return
class CameraRepo:
    BASE_FILTER = {"status":"online","ai_enabled":True,"soft_delete":False}
    def __init__(self):
        self.cameras_collection=cameras_collection
    def get_all_active_cameras(self):
        return [Return.model_validate(doc) for doc in self.cameras_collection.find(self.BASE_FILTER)]
    def get_camera_by_id(self,camera_id:str):
        doc=self.cameras_collection.find_one({**self.BASE_FILTER,"_id": to_object_id(camera_id)})
        if doc:
            return Return.model_validate(doc)
        return None
    def get_cameras_by_shop_id(self,shop_id:str):
        return [Return.model_validate(doc) for doc in self.cameras_collection.find({**self.BASE_FILTER,"shop_id": to_object_id(shop_id)})]