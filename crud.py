from sqlalchemy.orm import Session
import models
from datetime import datetime
# Master
def list_vendors(db: Session): return db.query(models.Vendor).order_by(models.Vendor.id).all()
def create_vendor(db: Session, payload: dict): v = models.Vendor(**payload); db.add(v); db.commit(); db.refresh(v); return v
def list_customers(db: Session): return db.query(models.Customer).order_by(models.Customer.id).all()
def list_products(db: Session): return db.query(models.Product).order_by(models.Product.id).all()
def list_warehouses(db: Session): return db.query(models.Warehouse).order_by(models.Warehouse.id).all()
# Procurement/Orders
def list_purchase_orders(db: Session): return db.query(models.PurchaseOrder).order_by(models.PurchaseOrder.id).all()
def create_purchase_order(db: Session, payload: dict): po = models.PurchaseOrder(**payload); db.add(po); db.commit(); db.refresh(po); return po
def approve_purchase_order(db: Session, order_id:int, approver:str):
    po = db.query(models.PurchaseOrder).filter(models.PurchaseOrder.id==order_id).first()
    if not po: return None
    po.approval_status='approved'; po.approved_by=approver; po.approved_at=datetime.utcnow(); po.status='open'
    db.commit(); db.refresh(po); return po
# Inventory
def list_inventory(db: Session): return db.query(models.Inventory).order_by(models.Inventory.id).all()
def upsert_inventory(db: Session, payload: dict):
    pid = int(payload.get('product_id')); wid = int(payload.get('warehouse_id')); qty = float(payload.get('quantity',0))
    item = db.query(models.Inventory).filter(models.Inventory.product_id==pid, models.Inventory.warehouse_id==wid).first()
    if item:
        item.quantity += qty; item.last_updated = datetime.utcnow()
    else:
        item = models.Inventory(product_id=pid, warehouse_id=wid, quantity=qty); db.add(item)
    db.commit(); db.refresh(item); return item
# Finance
def list_gl_accounts(db: Session): return db.query(models.GLAccount).order_by(models.GLAccount.code).all()
def create_gl_account(db: Session, payload: dict): a = models.GLAccount(**payload); db.add(a); db.commit(); db.refresh(a); return a
def list_journal_entries(db: Session): return db.query(models.JournalEntry).order_by(models.JournalEntry.id).all()
def create_journal_entry(db: Session, payload: dict): entry = models.JournalEntry(**payload); db.add(entry); db.commit(); db.refresh(entry); return entry
def list_ap(db: Session): return db.query(models.AccountsPayable).order_by(models.AccountsPayable.id).all()
def create_ap(db: Session, payload: dict): ap = models.AccountsPayable(**payload); db.add(ap); db.commit(); db.refresh(ap); return ap
def list_ar(db: Session): return db.query(models.AccountsReceivable).order_by(models.AccountsReceivable.id).all()
def create_ar(db: Session, payload: dict): ar = models.AccountsReceivable(**payload); db.add(ar); db.commit(); db.refresh(ar); return ar
def list_cash_accounts(db: Session): return db.query(models.CashBankAccount).order_by(models.CashBankAccount.id).all()
def create_cash_account(db: Session, payload: dict): c = models.CashBankAccount(**payload); db.add(c); db.commit(); db.refresh(c); return c
def list_budgets(db: Session): return db.query(models.Budget).order_by(models.Budget.id).all()
def list_fixed_assets(db: Session): return db.query(models.FixedAsset).order_by(models.FixedAsset.id).all()
def list_cost_centers(db: Session): return db.query(models.CostCenter).order_by(models.CostCenter.id).all()
def list_tax_records(db: Session): return db.query(models.TaxRecord).order_by(models.TaxRecord.id).all()
def list_pl_snapshots(db: Session): return db.query(models.PLSnapshot).order_by(models.PLSnapshot.id.desc()).all()
def create_pl_snapshot(db: Session, payload: dict): snap = models.PLSnapshot(**payload); db.add(snap); db.commit(); db.refresh(snap); return snap
def list_kpis(db: Session): return db.query(models.KPI).order_by(models.KPI.id.desc()).all()
def create_kpi(db: Session, payload: dict): k = models.KPI(**payload); db.add(k); db.commit(); db.refresh(k); return k
def search_all(db: Session, q: str):
    qlike = f"%{q}%"
    results = {'vendors': [v.name for v in db.query(models.Vendor).filter(models.Vendor.name.ilike(qlike)).all()],
               'products': [p.name for p in db.query(models.Product).filter(models.Product.name.ilike(qlike)).all()],
               'purchase_orders': [po.id for po in db.query(models.PurchaseOrder).filter(models.PurchaseOrder.vendor_name.ilike(qlike)).all()],
               'sales_orders': [so.id for so in db.query(models.SalesOrder).filter(models.SalesOrder.customer_name.ilike(qlike)).all()]}
    return results
