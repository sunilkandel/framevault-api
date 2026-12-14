from pydantic import BaseModel


class PostCreate(BaseModel):
    title: str
    content: str
    author: str
    likes: int
    is_funny: bool


class PostResponse(BaseModel):
    title: str
    content: str
    author: str
    likes: int








