from fastapi import APIRouter
from app.config.database import db
from app.schemas.user import UserCreate

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
async def create_user(user: UserCreate):
    result = await db.users.insert_one(user.model_dump())

    return {
        "id": str(result.inserted_id),
        "message": "User created"
    }