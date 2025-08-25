"""SQLAlchemy database models for sales and customer data.

This module provides the core data models for the analytics package:
- Customer: Customer information and relationships
- Sale: Sales transaction data
- DatabaseManager: Database connection and session management
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import (
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    create_engine,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker

Base = declarative_base()


class Customer(Base):
    """Customer model representing customer data"""

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    tier = Column(String(20), nullable=False, default="bronze")  # bronze, silver, gold
    joined_date = Column(DateTime, default=datetime.utcnow)

    # Relationship to sales
    sales = relationship("Sale", back_populates="customer")

    def __repr__(self):
        return f"<Customer(id={self.id}, name='{self.name}', tier='{self.tier}')>"


class Sale(Base):
    """Sale model representing individual sales transactions"""

    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    product = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    price = Column(Float, nullable=False)
    sale_date = Column(DateTime, default=datetime.utcnow)

    # Relationship to customer
    customer = relationship("Customer", back_populates="sales")

    @property
    def total_amount(self) -> float:
        """Calculate total amount for this sale"""
        return self.quantity * self.price

    def __repr__(self):
        return f"<Sale(id={self.id}, product='{self.product}', amount=${self.total_amount:.2f})>"


class DatabaseManager:
    """Manages database connections and sessions"""

    def __init__(self, database_url: str = "sqlite:///./data/analytics.db"):
        self.database_url = database_url
        self.engine = create_engine(database_url, echo=False)
        self.SessionLocal = sessionmaker(
            autocommit=False, autoflush=False, bind=self.engine
        )

    def create_tables(self):
        """Create all tables in the database"""
        Base.metadata.create_all(bind=self.engine)

    def get_session(self):
        """Get a new database session"""
        return self.SessionLocal()

    def close_engine(self):
        """Close the database engine"""
        self.engine.dispose()


# Package exports
__all__ = ["Base", "Customer", "DatabaseManager", "Sale"]
