from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
import crud
router = APIRouter()
def get_db():
    db = SessionLocal(); 
    try: yield db
    finally: db.close()
@router.get('/vendors')
def vendors(db: Session = Depends(get_db)): return crud.list_vendors(db)
@router.get('/customers')
def customers(db: Session = Depends(get_db)): return crud.list_customers(db)
@router.get('/products')
def products(db: Session = Depends(get_db)): return crud.list_products(db)
@router.get('/warehouses')
def warehouses(db: Session = Depends(get_db)): return crud.list_warehouses(db)
