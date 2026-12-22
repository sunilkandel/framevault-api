from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

from .db import Post, create_db_and_tables, get_session
from .schemas import PostCreate, PostResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def hello_world():
    return {"message": "Hello World"}


posts = {
    1: {"title": "Sunil Saves the Day", "content": "Power went out. Sunil fixed the fuse in 5 minutes.", "author": "Ramesh", "likes": 128, "is_funny": False},
    2: {"title": "Why My Momo Disappears", "content": "I made 20 momos. Now there are 6. Nobody knows anything.", "author": "Sita", "likes": 542, "is_funny": True},
    3: {"title": "5 Morning Habits", "content": "Wake up at 6, drink water, walk 15 minutes.", "author": "Nabin", "likes": 310, "is_funny": False},
    4: {"title": "Guitar in 30 Days", "content": "Day 30: the neighbours asked me to stop playing.", "author": "Sunil", "likes": 410, "is_funny": True},
    5: {"title": "Pokhara in Rs. 8,000", "content": "Bus, cheap room, dal bhat, and a free sunrise.", "author": "Ashmita", "likes": 275, "is_funny": False},
    6: {"title": "My Slow WiFi", "content": "It works at 3 AM. It dies when my meeting starts.", "author": "Kiran", "likes": 689, "is_funny": True}, 
    7: {"title": "Saving Rs. 50,000", "content": "I tracked every rupee and cut 3 subscriptions.", "author": "Bishal", "likes": 452, "is_funny": False},
    8: {"title": "Letter to My Younger Self", "content": "Stop worrying so much. Start earlier.", "author": "Pratima", "likes": 366, "is_funny": False},
    9: {"title": "Street Cricket Rules", "content": "Ball in the neighbour's yard means you are out.", "author": "Sunil", "likes": 503, "is_funny": True},
    10: {"title": "New Laptop Review", "content": "Battery lasts 9 hours. Keyboard is okay.", "author": "Kiran", "likes": 97, "is_funny": False},
}

@app.get("/posts")
def get_all_posts(limit: Annotated[int, Query(ge=1, le=100)] = 10):
    if limit:
        return list(posts.values())[:limit]
    return posts




@app.get("/posts/{id}")
def get_post(id:int) -> list[PostResponse]:

    if id not in posts:
        raise HTTPException(status_code=404, detail="Post not found !")

    return posts.get(id)

@app.post("/posts", status_code=201, response_model=PostResponse)
def create_posts(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content,"author": post.author, "likes": post.likes, "is_funny": post.is_funny}
    posts[max(posts.keys()) + 1] = new_post

    return new_post

