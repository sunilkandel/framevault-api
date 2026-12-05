from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI()

@app.get("/")
def hello_world():
    return {"message": "Hello World"}


post = {1: {"Title": "Hero", "Content": "Sunil is hero", "funny": True}}


@app.get("/posts")
def get_all_posts(limit: Annotated[int, Query(ge=1, le=100)] = 10):
    if limit:
        return list(post.values())[:limit]
    return post




@app.get("/posts/{id}")
def get_post(id:int):

    if id not in post:
        raise HTTPException(status_code=404, detail="Post not found !")

    return post.get(id)




