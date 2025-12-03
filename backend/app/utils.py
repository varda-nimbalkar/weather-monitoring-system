from bson import ObjectId
from fastapi import HTTPException

def objectid_str(obj_id):
    """
    Convert a MongoDB ObjectId to string.
    """
    if not ObjectId.is_valid(obj_id):
        raise HTTPException(status_code=400, detail=f"Invalid ObjectId {obj_id}")
    return str(obj_id)

def get_objectid(id_str):
    """
    Convert string to MongoDB ObjectId.
    """
    if not ObjectId.is_valid(id_str):
        raise HTTPException(status_code=400, detail=f"Invalid ObjectId {id_str}")
    return ObjectId(id_str)
