from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./autonomos.db")
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class InventoryItem(Base):
    __tablename__ = "inventory_items"
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, index=True)
    name = Column(String, index=True)
    category = Column(String)
    current_stock = Column(Integer, default=0)
    min_stock = Column(Integer, default=10)
    max_stock = Column(Integer, default=100)
    unit_cost = Column(Float)
    selling_price = Column(Float)
    supplier_id = Column(Integer, ForeignKey("vendors.id"))
    last_updated = Column(DateTime, default=datetime.utcnow)
    supplier = relationship("Vendor", back_populates="inventory_items")
    sales_history = relationship("SalesHistory", back_populates="item")

class Vendor(Base):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    address = Column(Text)
    category = Column(String)
    lead_time_days = Column(Integer, default=7)
    payment_terms = Column(String, default="Net 30")
    is_active = Column(Boolean, default=True)
    inventory_items = relationship("InventoryItem", back_populates="supplier")

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(String, unique=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    department = Column(String)
    role = Column(String)
    hourly_rate = Column(Float)
    max_hours_per_week = Column(Integer, default=40)
    skills = Column(Text)  # JSON string
    availability = Column(Text)  # JSON string
    is_active = Column(Boolean, default=True)
    shifts = relationship("Shift", back_populates="employee")

class Shift(Base):
    __tablename__ = "shifts"
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    date = Column(DateTime)
    start_time = Column(String)
    end_time = Column(String)
    department = Column(String)
    status = Column(String, default="scheduled")  # scheduled, completed, cancelled
    employee = relationship("Employee", back_populates="shifts")

class SalesHistory(Base):
    __tablename__ = "sales_history"
    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey("inventory_items.id"))
    date = Column(DateTime, default=datetime.utcnow)
    quantity_sold = Column(Integer)
    revenue = Column(Float)
    item = relationship("InventoryItem", back_populates="sales_history")

class AgentAction(Base):
    __tablename__ = "agent_actions"
    id = Column(Integer, primary_key=True, index=True)
    action_type = Column(String)  # inventory_reorder, shift_adjustment, etc.
    description = Column(Text)
    parameters = Column(Text)  # JSON string
    status = Column(String, default="pending")  # pending, approved, rejected, executed
    priority = Column(String, default="medium")  # low, medium, high
    created_at = Column(DateTime, default=datetime.utcnow)
    executed_at = Column(DateTime)
    explanation = Column(Text)  # AI explanation
    requires_approval = Column(Boolean, default=False)
    approved_by = Column(String)
    approval_notes = Column(Text)

class EmailLog(Base):
    __tablename__ = "email_logs"
    id = Column(Integer, primary_key=True, index=True)
    recipient = Column(String)
    subject = Column(String)
    body = Column(Text)
    status = Column(String)  # sent, failed, pending
    error_message = Column(Text)
    sent_at = Column(DateTime, default=datetime.utcnow)
    related_action_id = Column(Integer, ForeignKey("agent_actions.id"))

# Create all tables
Base.metadata.create_all(bind=engine)
