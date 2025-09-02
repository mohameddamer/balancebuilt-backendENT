from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import crud
router = APIRouter()
def get_db():
    db = SessionLocal(); 
    try: yield db
    finally: db.close()
@router.get('/purchase_orders')
def purchase_orders(db: Session = Depends(get_db)): return crud.list_purchase_orders(db)
@router.post('/purchase_orders')
def create_po(payload: dict, db: Session = Depends(get_db)): return crud.create_purchase_order(db, payload)
@router.post('/purchase_orders/{order_id}/approve')
def approve_po(order_id: int, payload: dict, db: Session = Depends(get_db)):
    approver = payload.get('approver') or 'system'
    po = crud.approve_purchase_order(db, order_id, approver)
    if not po: raise HTTPException(status_code=404, detail='PO not found')
    return po
