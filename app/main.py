from fastapi import FastAPI
from app.routes.health import router as health_router
from app.routes.test_db import router as test_db_router
from app.routes.user import router as user_router
from app.routes.auth import router as auth_router
from app.routes.post import router as post_router

app = FastAPI()
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(post_router)


@app.get("/")
async def root():
    return {"message": "FastAPI Server Running"}