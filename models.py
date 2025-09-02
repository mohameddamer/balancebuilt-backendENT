from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

# MASTER DATA
class Customer(Base):
    __tablename__ = 'customers'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String)
    phone = Column(String)
    address = Column(String)
    country = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Vendor(Base):
    __tablename__ = 'vendors'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String)
    phone = Column(String)
    address = Column(String)
    country = Column(String)
    tax_id = Column(String)
    contact_person = Column(String)
    payment_terms = Column(String)
    credit_limit = Column(Float, default=0.0)
    status = Column(String, default='active')
    created_at = Column(DateTime, default=datetime.utcnow)

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    category = Column(String)
    unit_price = Column(Float, default=0.0)
    unit_cost = Column(Float, default=0.0)
    supplier_id = Column(Integer, ForeignKey('vendors.id'))
    reorder_level = Column(Float, default=0.0)
    ean = Column(String)
    active = Column(Boolean, default=True)
    supplier = relationship("Vendor", backref="products")

class Warehouse(Base):
    __tablename__ = 'warehouses'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    location = Column(String)
    capacity = Column(Float)
    manager = Column(String)
    contact = Column(String)
    active = Column(Boolean, default=True)

class Inventory(Base):
    __tablename__ = 'inventory'
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey('products.id'))
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'))
    quantity = Column(Float, default=0.0)
    reserved = Column(Float, default=0.0)
    safety_stock = Column(Float, default=0.0)
    lead_time_days = Column(Integer, default=0)
    last_updated = Column(DateTime, default=datetime.utcnow)
    product = relationship("Product")
    warehouse = relationship("Warehouse")

# PROCUREMENT & SALES
class PurchaseRequisition(Base):
    __tablename__ = 'purchase_requisitions'
    id = Column(Integer, primary_key=True, index=True)
    requested_by = Column(String)
    department = Column(String)
    req_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default='open')
    notes = Column(Text)

class PurchaseOrder(Base):
    __tablename__ = 'purchase_orders'
    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey('vendors.id'))
    vendor_name = Column(String)
    order_date = Column(DateTime, default=datetime.utcnow)
    delivery_date = Column(DateTime)
    status = Column(String, default='draft')
    approval_status = Column(String, default='pending')
    approved_by = Column(String)
    approved_at = Column(DateTime)
    currency = Column(String, default='USD')
    total_amount = Column(Float, default=0.0)
    notes = Column(Text)
    vendor = relationship("Vendor")

class PurchaseOrderLine(Base):
    __tablename__ = 'purchase_order_lines'
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey('purchase_orders.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Float, default=1.0)
    unit_cost = Column(Float, default=0.0)
    line_total = Column(Float, default=0.0)

class SalesOrder(Base):
    __tablename__ = 'sales_orders'
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey('customers.id'))
    customer_name = Column(String)
    order_date = Column(DateTime, default=datetime.utcnow)
    delivery_date = Column(DateTime)
    status = Column(String, default='draft')
    currency = Column(String, default='USD')
    total_amount = Column(Float, default=0.0)
    notes = Column(Text)
    customer = relationship("Customer")

class SalesOrderLine(Base):
    __tablename__ = 'sales_order_lines'
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey('sales_orders.id'))
    product_id = Column(Integer, ForeignKey('products.id'))
    description = Column(String)
    quantity = Column(Float, default=1.0)
    unit_price = Column(Float, default=0.0)
    line_total = Column(Float, default=0.0)

# FINANCE MODULES
class GLAccount(Base):
    __tablename__ = 'gl_accounts'
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    type = Column(String)
    description = Column(Text)
    balance = Column(Float, default=0.0)

class JournalEntry(Base):
    __tablename__ = 'journal_entries'
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.utcnow)
    reference = Column(String)
    memo = Column(Text)

class JournalEntryLine(Base):
    __tablename__ = 'journal_entry_lines'
    id = Column(Integer, primary_key=True, index=True)
    entry_id = Column(Integer, ForeignKey('journal_entries.id'))
    account_id = Column(Integer, ForeignKey('gl_accounts.id'))
    debit = Column(Float, default=0.0)
    credit = Column(Float, default=0.0)
    description = Column(Text)

class AccountsPayable(Base):
    __tablename__ = 'accounts_payable'
    id = Column(Integer, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey('vendors.id'))
    invoice_number = Column(String)
    due_date = Column(DateTime)
    invoice_date = Column(DateTime)
    amount = Column(Float, default=0.0)
    currency = Column(String, default='USD')
    paid = Column(Boolean, default=False)
    payment_date = Column(DateTime)
    status = Column(String, default='open')
    vendor = relationship("Vendor")

class AccountsReceivable(Base):
    __tablename__ = 'accounts_receivable'
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey('customers.id'))
    invoice_number = Column(String)
    due_date = Column(DateTime)
    invoice_date = Column(DateTime)
    amount = Column(Float, default=0.0)
    currency = Column(String, default='USD')
    collected = Column(Boolean, default=False)
    collection_date = Column(DateTime)
    status = Column(String, default='open')
    customer = relationship("Customer")

class CashBankAccount(Base):
    __tablename__ = 'cash_bank_accounts'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    bank_name = Column(String)
    account_number = Column(String)
    currency = Column(String)
    balance = Column(Float, default=0.0)

class Budget(Base):
    __tablename__ = 'budgets'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    fiscal_year = Column(Integer)
    total_amount = Column(Float, default=0.0)
    notes = Column(Text)

class FixedAsset(Base):
    __tablename__ = 'fixed_assets'
    id = Column(Integer, primary_key=True, index=True)
    tag = Column(String)
    description = Column(String)
    acquisition_date = Column(DateTime)
    cost = Column(Float, default=0.0)
    useful_life_years = Column(Float, default=0.0)
    accumulated_depreciation = Column(Float, default=0.0)
    net_value = Column(Float, default=0.0)

class CostCenter(Base):
    __tablename__ = 'cost_centers'
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String)
    name = Column(String)
    manager = Column(String)

class TaxRecord(Base):
    __tablename__ = 'tax_records'
    id = Column(Integer, primary_key=True, index=True)
    jurisdiction = Column(String)
    period_start = Column(DateTime)
    period_end = Column(DateTime)
    tax_amount = Column(Float, default=0.0)
    notes = Column(Text)

class PLSnapshot(Base):
    __tablename__ = 'pl_snapshots'
    id = Column(Integer, primary_key=True, index=True)
    period_start = Column(DateTime)
    period_end = Column(DateTime)
    total_revenue = Column(Float, default=0.0)
    cogs = Column(Float, default=0.0)
    gross_profit = Column(Float, default=0.0)
    operating_expenses = Column(Float, default=0.0)
    ebitda = Column(Float, default=0.0)
    net_profit = Column(Float, default=0.0)
    fx_gain_loss = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)

class KPI(Base):
    __tablename__ = 'kpis'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    value = Column(Float)
    note = Column(String)
    date = Column(DateTime, default=datetime.utcnow)
