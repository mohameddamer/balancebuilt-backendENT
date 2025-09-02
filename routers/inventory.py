from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud
router = APIRouter()
def get_db():
    db = SessionLocal(); 
    try: yield db
    finally: db.close()
@router.get('/inventory')
def inventory(db: Session = Depends(get_db)): return crud.list_inventory(db)
@router.post('/inventory')
def upsert_inventory(payload: dict, db: Session = Depends(get_db)): return crud.upsert_inventory(db, payload)
