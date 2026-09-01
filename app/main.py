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
    # sort of protecting sql injection here : %s
    cursor.execute("""INSERT INTO posts (title,content,published) VALUES (%s,%s,%s) RETURNING *""",(post.title,post.content,post.published))
    new_post = cursor.fetchone()
    conn.commit()
    return {"Post" : new_post}



# @app.get("/post/latest")
# def get_latest_post():
#     post = posts[len(posts)-1]
#     return{"Post":post}


@app.get("/post/{id}") #path parameter
def get_post(id: int):
    cursor.execute(""" SELECT * FROM posts WHERE id = %s""",(id,))
    post = cursor.fetchone()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Post not Found !!")
    return {"Message" : post}


@app.delete("/post/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int):
    cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(id,))
    post = cursor.fetchone()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post id {id} doesn't exist!"
        )
    conn.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/post/{id}")
def update_post(id : int , post:Post):
    cursor.execute("""UPDATE posts SET title = %s , content = %s , published = %s WHERE id = %s RETURNING *""",(post.title,post.content,post.published,id,))
    updated_post = cursor.fetchone()
    if updated_post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post id {id} doesn't exist!"
        )
    conn.commit()
    return {"Message" : updated_post}