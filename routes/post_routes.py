from fastapi import APIRouter
from redis_client import redis_client
from rabbitmq import send_post_message
import json

router = APIRouter()

FAKE_DB = []

@router.post("/post")
async def create_post(user_id: int, title: str):
    await send_post_message({
        "user_id": user_id,
        "title": title
    })

    redis_client.delete(f"posts:{user_id}")

    return {"message": "Post sent to queue"}

@router.get("/posts/{user_id}")
def get_posts(user_id: int):
    cached = redis_client.get(f"posts:{user_id}")
    if cached:
        return json.loads(cached)

    posts = [p for p in FAKE_DB if p["user_id"] == user_id]

    redis_client.setex(f"posts:{user_id}", 60, json.dumps(posts))
    return posts
