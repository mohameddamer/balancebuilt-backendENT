from fastapi import APIRouter, Depends
from database import SessionLocal
from sqlalchemy.orm import Session
import crud
router = APIRouter()
def get_db():
    db = SessionLocal(); 
    try: yield db
    finally: db.close()
@router.get('/q/{query}')
def search(query: str, db: Session = Depends(get_db)):
    return crud.search_all(db, query)
