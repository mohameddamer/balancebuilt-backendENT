from database import SessionLocal, init_db
import models
from datetime import datetime, timedelta
def seed():
    init_db(); db = SessionLocal()
    if db.query(models.Vendor).count() == 0:
        db.add(models.Vendor(name='Global Supplies Inc', email='sales@globalsup.com', phone='+1-555-0101', address='100 Supply Rd', country='USA', tax_id='GS-100', contact_person='Jane Doe', payment_terms='Net 45', credit_limit=200000))
    if db.query(models.Customer).count() == 0:
        db.add(models.Customer(name='Enterprise Buyer', email='purchasing@enterprise.com', phone='+1-555-0202', address='200 Buyer Ln', country='USA'))
    if db.query(models.Product).count() == 0:
        db.add(models.Product(sku='PRD-1000', name='Enterprise Widget', description='High grade widget', category='Hardware', unit_price=250.0, unit_cost=150.0, supplier_id=1, reorder_level=500))
    if db.query(models.Warehouse).count() == 0:
        db.add(models.Warehouse(name='Main Distribution', location='Dallas, TX', capacity=500000, manager='Ops Lead', contact='ops@company.com'))
    if db.query(models.Inventory).count() == 0:
        db.add(models.Inventory(product_id=1, warehouse_id=1, quantity=12000, safety_stock=1000, lead_time_days=14))
    if db.query(models.PurchaseOrder).count() == 0:
        db.add(models.PurchaseOrder(vendor_id=1, vendor_name='Global Supplies Inc', total_amount=150000.0, approval_status='approved', status='open'))
    if db.query(models.PLSnapshot).count() == 0:
        db.add(models.PLSnapshot(period_start=datetime.utcnow()-timedelta(days=30), period_end=datetime.utcnow(), total_revenue=500000, cogs=200000, gross_profit=300000, operating_expenses=120000, ebitda=180000, net_profit=150000, fx_gain_loss=2000))
    if db.query(models.GLAccount).count() == 0:
        db.add(models.GLAccount(code='1000', name='Cash', type='Asset', description='Cash on hand', balance=1000000))
        db.add(models.GLAccount(code='2000', name='Accounts Payable', type='Liability', description='AP', balance=50000))
        db.add(models.GLAccount(code='4000', name='Revenue', type='Revenue', description='Sales Revenue', balance=0))
    db.commit(); db.close(); print('seed complete')
if __name__=='__main__': seed()
