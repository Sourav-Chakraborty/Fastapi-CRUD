from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from bson import ObjectId
from datetime import datetime
from app.config.database import db
from app.schemas.post import PostCreate, PostUpdate, PostResponse
from app.dependencies.auth import get_current_user

router = APIRouter(prefix="/posts", tags=["Posts"])

def serialize_post(post) -> dict:
    return {
        "id": str(post["_id"]),
        "title": post["title"],
        "content": post["content"],
        "owner_id": post["owner_id"],
        "created_at": post["created_at"]
    }

# CREATE
@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(post: PostCreate, current_user: dict = Depends(get_current_user)):
    post_dict = post.model_dump()
    post_dict["owner_id"] = str(current_user["_id"])
    post_dict["created_at"] = datetime.utcnow()
    
    result = await db.posts.insert_one(post_dict)
    inserted_post = await db.posts.find_one({"_id": result.inserted_id})
    return serialize_post(inserted_post)

# READ ALL (Authenticated user's posts only)
@router.get("/", response_model=List[PostResponse])
async def list_posts(current_user: dict = Depends(get_current_user)):
    cursor = db.posts.find({"owner_id": str(current_user["_id"])})
    posts = []
    async for post in cursor:
        posts.append(serialize_post(post))
    return posts

# READ ONE
@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: str, current_user: dict = Depends(get_current_user)):
    try:
        oid = ObjectId(post_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid post ID format")

    post = await db.posts.find_one({"_id": oid})
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    
    if post["owner_id"] != str(current_user["_id"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have permission to access this post")
        
    return serialize_post(post)

# UPDATE
@router.put("/{post_id}", response_model=PostResponse)
async def update_post(post_id: str, post_update: PostUpdate, current_user: dict = Depends(get_current_user)):
    try:
        oid = ObjectId(post_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid post ID format")

    post = await db.posts.find_one({"_id": oid})
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    
    if post["owner_id"] != str(current_user["_id"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have permission to update this post")
    
    update_data = {k: v for k, v in post_update.model_dump().items() if v is not None}
    if update_data:
        await db.posts.update_one({"_id": oid}, {"$set": update_data})
        post = await db.posts.find_one({"_id": oid})
        
    return serialize_post(post)

# DELETE
@router.delete("/{post_id}", status_code=status.HTTP_200_OK)
async def delete_post(post_id: str, current_user: dict = Depends(get_current_user)):
    try:
        oid = ObjectId(post_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid post ID format")

    post = await db.posts.find_one({"_id": oid})
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    
    if post["owner_id"] != str(current_user["_id"]):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have permission to delete this post")
        
    await db.posts.delete_one({"_id": oid})
    return {"message": "Post deleted successfully"}
