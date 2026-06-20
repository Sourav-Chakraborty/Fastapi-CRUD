from fastapi import APIRouter, HTTPException
from app.config.database import db
from app.schemas.auth import UserRegister, UserLogin
from app.utils.password import hash_password, verify_password
from app.utils.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])


# REGISTER
@router.post("/register")
async def register(user: UserRegister):

    existing_user = await db.users.find_one({"email": user.email})

    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_pw = hash_password(user.password)

    user_dict = user.model_dump()
    user_dict["password"] = hashed_pw

    result = await db.users.insert_one(user_dict)

    return {
        "id": str(result.inserted_id),
        "message": "User registered"
    }


# LOGIN
@router.post("/login")
async def login(user: UserLogin):

    db_user = await db.users.find_one({"email": user.email})

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    print(db_user)
    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token({
        "user_id": str(db_user["_id"]),
        "email": db_user["email"]
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }