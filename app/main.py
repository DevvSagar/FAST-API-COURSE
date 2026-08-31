from fastapi import FastAPI , HTTPException , status , Response
from pydantic import BaseModel
from typing import Optional 
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time

app = FastAPI()



class Post(BaseModel):
    title : str
    content : str
    published : bool = True
    rating : Optional[int] = None


while True:
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="FAST-API",
            user="postgres",
            password="data_99180",
            cursor_factory=RealDictCursor
        )
        cursor = conn.cursor()
        print("Database Connected Sucessfully.")
        break
    except Exception as error:
        print("Connection Failed")
        print("Error was : ", error)
        time.sleep(2)




posts = [{"title": "post - 1" , "content": "post 1 ka content" , "id":0},{"title": "post - 2" , "content": "post 2 ka content" , "id": 1}]




def findPost(id):
    for p in posts:
        if p["id"] == id:
            return p
        
def delete_posts(id):
    for i,p in enumerate(posts):
        if p["id"] == id:
            return i

@app.get("/")
def root():
    return {"Message": "FastAPI is Working !!"}



@app.get("/posts")
def get_posts():
    cursor.execute(""" SELECT * FROM posts """)
    post = cursor.fetchall()
    print(post)
    return {"Message": post}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    post_dict = post.dict()
    post_dict["id"] = randrange(0,10000)
    posts.append(post_dict)
    return {"Post" : post_dict}



@app.get("/post/latest")
def get_latest_post():
    post = posts[len(posts)-1]
    return{"Post":post}


@app.get("/post/{id}") #path parameter
def get_post(id: int):
    post = findPost(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post id {id} dosen't Exists !!")
    return {"Message" : f"here is you post : {post}"}


@app.delete("/post/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int):
    index = delete_posts(id)
    if index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post id {id} doesn't exist!"
        )
    posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/post/{id}")
def update_post(id : int , post:Post):
    index = delete_posts(id)
    if index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post id {id} doesn't exist!"
        )

    posts_dict = post.dict()
    posts_dict["id"] = id
    posts[index] = posts_dict


    return {"Message" : "Post Updated."}