from fastapi import APIRouter
from app.config.database import db

router = APIRouter()

@router.get("/test-db")
async def test_db():
    collection = db.users

    result = await collection.insert_one({
        "name": "test user"
    })

    return {
        "inserted_id": str(result.inserted_id)
    }