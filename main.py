from fastapi import FastAPI
from auth import create_token
from redis_client import redis_client
from routes.post_routes import router as post_router

app = FastAPI()

app.include_router(post_router)

@app.post("/login")
def login(user_id: int):
    token = create_token(user_id)

    # Store session in Redis
    redis_client.setex(f"session:{user_id}", 3600, token)

    return {"token": token}
