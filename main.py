from fastapi import FastAPI , Body
from pydantic import BaseModel


app = FastAPI()



class Post(BaseModel):
    title : str
    content : str


@app.get("/")
def root():
    return {"Message": "FastAPI is Working !!"}


@app.post("/create-post")
def create_post(new_post: Post):
    print(new_post.title)
    return {"Post" : "Created Successfully !!"}