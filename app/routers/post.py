from unittest import skip

from sqlalchemy import func

from .. import model, schemas, utils, oauth2
from fastapi import FastAPI, Response, HTTPException, status,Depends, APIRouter
from sqlalchemy.orm import Session
from ..database import get_db
from typing import List, Optional

import app
router = APIRouter(
    prefix="/posts",
    tags=['Posts']
)





# @app.get("/")
# def root():
#     return {"message": "Hello World"} #uvicorn main:app    #runcode
# #uvicorn main:app --reload runcode 
# # @app.get("/sqlalchemy")
# # def test_posts(db: Session = Depends(get_db)):
# #     posts = db.query(model.Post).all()
# #     return { "data": posts}
@router.get("/",response_model=List[schemas.PostOut])
def read_item(db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)
              ,Limit: int = 10,skip: int = 0,search: Optional[str] = ""):
        # posts = cursor.execute("""SELECT * FROM post""")
        # posts = cursor.fetchall()
    print(Limit)
    print(current_user)
    # posts = db.query(model.Post).filter(model.Post.title.contains(search)).limit(Limit).offset(skip).all()
    
    result = db.query(model.Post,func.count(model.Vote.post_id).label("votes")).join(
        model.Vote, model.Vote.post_id == model.Post.id, isouter=True).group_by(
            model.Post.id).filter(
                model.Post.title.contains(search)).limit(Limit).offset(skip).all()
    
    return  result
@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_posts(post: schemas.CreatePost ,db: Session = Depends(get_db),current_user: model.User = Depends(oauth2.get_current_user)):
    #  cursor.execute("""INSERT INTO post ( published, title, content)
    #                 VALUES (%s, %s, %s)   RETURNING * """,
    #                 (post.published,post.title, post.content))
    #  new_post = cursor.fetchone()
    #  conn.commit()
    print(current_user.email)
    # new_post = model.Post(title=post.title, content=post.content, published=post.published)
    new_post = model.Post(**post.dict(), owner_id=current_user.id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
   
    return new_post

@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id: int,db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""SELECT * FROM post WHERE id = %s""", (str(id),))
    # post = cursor.fetchone()
   
    
    
    post = db.query(model.Post,func.count(model.Vote.post_id).label("votes")).join(
            model.Vote, model.Vote.post_id == model.Post.id, isouter=True).group_by(
                model.Post.id).filter(model.Post.id == id).first()
        
        
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")
        # response.status_code = status.HTTP_404_NOT_FOUND   
        # return {"message": f"post with id: {id} was not found"}
    
    
    return  post
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""DELETE FROM post WHERE id = %s RETURNING *""", (str(id),))
    # delete_post = cursor.fetchone()
    # conn.commit()
    print(current_user)
    post = db.query(model.Post).filter(model.Post.id == id)
    
    if post.first() == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    if post.first().owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status   .HTTP_204_NO_CONTENT)
@router.put("/{id}",response_model=schemas.Post)
def update_post(id: int, post: schemas.CreatePost,db: Session = Depends(get_db),current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""UPDATE post SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",
    #                (post.title, post.content, post.published, str(id)))
    # updated_post = cursor.fetchone()
    # conn.commit()
    print(current_user)
    post_query = db.query(model.Post).filter(model.Post.id == id)
    posts = post_query.first()
    if posts == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    if posts.owner_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()
    db.refresh(posts)
    return posts