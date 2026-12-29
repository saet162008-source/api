from .. import model, schemas, utils
from fastapi import FastAPI, Response, HTTPException, status,Depends, APIRouter
from sqlalchemy.orm import Session
# import app
from ..database import get_db
router = APIRouter(
    prefix="/users",
    tags=['Users']
)
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.CreateUser, db: Session = Depends(get_db)):
    
    hashed_password = utils.hssh(user.password)
    user.password = hashed_password
    new_user=model.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user  

@router.get("/{id}",response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(model.User).filter(model.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id: {id} was not found")
    return  user