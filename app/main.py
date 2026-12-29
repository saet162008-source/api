
from fastapi import FastAPI
from . import model
from .database import engine
from .routers import post,user,auth,vote
from .config import settings
from fastapi.middleware.cors import CORSMiddleware
print(settings.database_username)
app = FastAPI()
# @app.on_event("startup")
# def create_tables():
#     model.Base.metadata.create_all(bind=engine)
origins = ["https://www.google.com","https://www.youtube.com","http://localhost:3000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)



app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
@app.get("/")
def root():
    return {"message": "Hello World"}
# class Post(BaseModel):
#     title: str
#     content: str
#     published: bool = True

# my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1}, {
#     "title": "favorite foods", "content": "I like pizza", "id": 2}]
# def find_post(id):
#     for p in my_posts:
#         if p['id'] == id:
#             return p
# def find_index_post(id):
#     for i, p in enumerate(my_posts):
#         if p['id'] == id:
#             return i   
# while True:
#     try:
#       conn = psycopg2.connect(host='localhost', database='fastapi', user='Diirou', password='123', cursor_factory=RealDictCursor)
#       cursor = conn.cursor()  
#       print("Database connection was successful")
#       break
#     except Exception as error:
#       print("Connecting to database failed")
#       print("Error:", error)
#       time.sleep(2)
 #uvicorn main:app    #runcode
#uvicorn main:app --reload runcode 
# @app.get("/sqlalchemy")
# def test_posts(db: Session = Depends(get_db)):
#     posts = db.query(model.Post).all()
#     return { "data": posts}
# @app.get("/posts",response_model=List[schemas.Post])
# def read_item(db: Session = Depends(get_db)):
#         # posts = cursor.execute("""SELECT * FROM post""")
#         # posts = cursor.fetchall()
#     posts = db.query(model.Post).all()
#     return  posts
# @app.post("/posts", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
# def create_posts(post: schemas.CreatePost ,db: Session = Depends(get_db)):
#     #  cursor.execute("""INSERT INTO post ( published, title, content)
#     #                 VALUES (%s, %s, %s)   RETURNING * """,
#     #                 (post.published,post.title, post.content))
#     #  new_post = cursor.fetchone()
#     #  conn.commit()
  
#     # new_post = model.Post(title=post.title, content=post.content, published=post.published)
#     new_post=model.Post(**post.dict())
#     db.add(new_post)
#     db.commit()
#     db.refresh(new_post)
   
#     return new_post

# @app.get("/posts/{id}",response_model=schemas.Post)
# def get_post(id: int,db: Session = Depends(get_db)):
#     # cursor.execute("""SELECT * FROM post WHERE id = %s""", (str(id),))
#     # post = cursor.fetchone()
#     post = db.query(model.Post).filter(model.Post.id == id).first()
#     if not post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")
#         # response.status_code = status.HTTP_404_NOT_FOUND   
#         # return {"message": f"post with id: {id} was not found"}
#     return  post
# @app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_post(id: int, db: Session = Depends(get_db)):
#     # cursor.execute("""DELETE FROM post WHERE id = %s RETURNING *""", (str(id),))
#     # delete_post = cursor.fetchone()
#     # conn.commit()
#     post = db.query(model.Post).filter(model.Post.id == id)
    
#     if post.first() == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
#     post.delete(synchronize_session=False)
#     db.commit()
#     return Response(status_code=status   .HTTP_204_NO_CONTENT)
# @app.put("/posts/{id}",response_model=schemas.Post)
# def update_post(id: int, post: schemas.CreatePost,db: Session = Depends(get_db)):
#     # cursor.execute("""UPDATE post SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""",
#     #                (post.title, post.content, post.published, str(id)))
#     # updated_post = cursor.fetchone()
#     # conn.commit()
#     post_query = db.query(model.Post).filter(model.Post.id == id)
#     posts = post_query.first()
#     if posts == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
#     post_query.update(post.dict(),synchronize_session=False)
#     db.commit()
#     db.refresh(posts)
#     return posts
# @app.post("/users", status_code=status.HTTP_201_CREATED)
# def create_user(user: schemas.CreateUser, db: Session = Depends(get_db)):
    
#     hashed_password = utils.hssh(user.password)
#     user.password = hashed_password
#     new_user=model.User(**user.dict())
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user  

# @app.get("/users/{id}",response_model=schemas.UserOut)
# def get_user(id: int, db: Session = Depends(get_db)):
#     user = db.query(model.User).filter(model.User.id == id).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id: {id} was not found")
#     return  user







