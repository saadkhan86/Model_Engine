from bson.objectid import ObjectId
def to_object_id(id:str):
    return ObjectId(id)