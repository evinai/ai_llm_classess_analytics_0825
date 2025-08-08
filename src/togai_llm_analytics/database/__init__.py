"""
Database operations and data seeding utilities.

This module provides database repository patterns and utilities:
- DataSeeder: Sample data generation for testing/demo
- DataRepository: Clean data access patterns
- setup_database: Database initialization helper
"""

import os
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from typing import List, Dict, Any
from ..models import Customer, Sale, DatabaseManager


class DataSeeder:
    """Handles seeding the database with sample data"""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def seed_sample_data(self) -> Dict[str, int]:
        """
        Seed the database with sample sales and customer data.

        Returns:
            Dictionary with counts of created records
        """
        session = self.db_manager.get_session()

        try:
            # Check if data already exists
            customer_count = session.query(Customer).count()
            sale_count = session.query(Sale).count()

            if customer_count > 0 or sale_count > 0:
                print(
                    f"Database already contains {customer_count} customers and {sale_count} sales"
                )
                return {"customers": customer_count, "sales": sale_count}

            # Create sample customers
            customers_data = [
                {"name": "Alice Johnson", "email": "alice@example.com", "tier": "gold"},
                {"name": "Bob Smith", "email": "bob@example.com", "tier": "silver"},
                {
                    "name": "Carol Williams",
                    "email": "carol@example.com",
                    "tier": "bronze",
                },
                {"name": "David Brown", "email": "david@example.com", "tier": "gold"},
                {"name": "Eva Davis", "email": "eva@example.com", "tier": "silver"},
            ]

            customers = []
            for customer_data in customers_data:
                customer = Customer(**customer_data)
                session.add(customer)
                customers.append(customer)

            session.commit()  # Commit to get customer IDs

            # Create sample sales
            sales_data = [
                {
                    "customer_id": customers[0].id,
                    "product": "Laptop",
                    "quantity": 1,
                    "price": 999.99,
                },
                {
                    "customer_id": customers[0].id,
                    "product": "Mouse",
                    "quantity": 2,
                    "price": 25.50,
                },
                {
                    "customer_id": customers[1].id,
                    "product": "Keyboard",
                    "quantity": 1,
                    "price": 79.99,
                },
                {
                    "customer_id": customers[1].id,
                    "product": "Monitor",
                    "quantity": 1,
                    "price": 299.99,
                },
                {
                    "customer_id": customers[2].id,
                    "product": "Laptop",
                    "quantity": 1,
                    "price": 1299.99,
                },
                {
                    "customer_id": customers[3].id,
                    "product": "Tablet",
                    "quantity": 1,
                    "price": 399.99,
                },
                {
                    "customer_id": customers[3].id,
                    "product": "Phone",
                    "quantity": 1,
                    "price": 699.99,
                },
                {
                    "customer_id": customers[4].id,
                    "product": "Headphones",
                    "quantity": 1,
                    "price": 149.99,
                },
                {
                    "customer_id": customers[2].id,
                    "product": "Charger",
                    "quantity": 3,
                    "price": 19.99,
                },
                {
                    "customer_id": customers[1].id,
                    "product": "Laptop",
                    "quantity": 1,
                    "price": 1199.99,
                },
            ]

            for sale_data in sales_data:
                sale = Sale(**sale_data)
                session.add(sale)

            session.commit()

            final_customer_count = session.query(Customer).count()
            final_sale_count = session.query(Sale).count()

            print(
                f"✅ Seeded database with {final_customer_count} customers and {final_sale_count} sales"
            )

            return {"customers": final_customer_count, "sales": final_sale_count}

        except Exception as e:
            session.rollback()
            print(f"❌ Error seeding database: {e}")
            raise
        finally:
            session.close()


class DataRepository:
    """Repository pattern for database operations"""

    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager

    def get_all_customers(self) -> List[Customer]:
        """Get all customers from the database"""
        session = self.db_manager.get_session()
        try:
            return session.query(Customer).all()
        finally:
            session.close()

    def get_all_sales(self) -> List[Sale]:
        """Get all sales from the database"""
        session = self.db_manager.get_session()
        try:
            return session.query(Sale).all()
        finally:
            session.close()

    def get_sales_with_customers(self) -> List[Sale]:
        """Get all sales with their associated customer data"""
        session = self.db_manager.get_session()
        try:
            return session.query(Sale).join(Customer).all()
        finally:
            session.close()

    def get_customer_by_id(self, customer_id: int) -> Customer:
        """Get a specific customer by ID"""
        session = self.db_manager.get_session()
        try:
            return session.query(Customer).filter(Customer.id == customer_id).first()
        finally:
            session.close()

    def get_sales_by_customer(self, customer_id: int) -> List[Sale]:
        """Get all sales for a specific customer"""
        session = self.db_manager.get_session()
        try:
            return session.query(Sale).filter(Sale.customer_id == customer_id).all()
        finally:
            session.close()

    def get_total_revenue(self) -> float:
        """Calculate total revenue from all sales"""
        session = self.db_manager.get_session()
        try:
            sales = session.query(Sale).all()
            return sum(sale.total_amount for sale in sales)
        finally:
            session.close()

    def get_customer_tier_distribution(self) -> Dict[str, int]:
        """Get distribution of customers by tier"""
        session = self.db_manager.get_session()
        try:
            customers = session.query(Customer).all()
            distribution = {}
            for customer in customers:
                tier = customer.tier
                distribution[tier] = distribution.get(tier, 0) + 1
            return distribution
        finally:
            session.close()

    def get_product_revenue_summary(self) -> List[Dict[str, Any]]:
        """Get revenue summary by product"""
        session = self.db_manager.get_session()
        try:
            sales = session.query(Sale).all()
            product_revenue = {}

            for sale in sales:
                product = sale.product
                if product not in product_revenue:
                    product_revenue[product] = {
                        "product": product,
                        "revenue": 0,
                        "quantity": 0,
                    }

                product_revenue[product]["revenue"] += sale.total_amount
                product_revenue[product]["quantity"] += sale.quantity

            # Sort by revenue descending
            return sorted(
                product_revenue.values(), key=lambda x: x["revenue"], reverse=True
            )
        finally:
            session.close()


def setup_database(
    database_url: str = "sqlite:///./data/analytics.db",
) -> DatabaseManager:
    """
    Set up the database with tables and sample data.

    Args:
        database_url: SQLAlchemy database URL

    Returns:
        Configured DatabaseManager instance
    """
    # Ensure data directory exists
    data_dir = os.path.dirname(database_url.replace("sqlite:///", ""))
    if data_dir and not os.path.exists(data_dir):
        os.makedirs(data_dir)

    # Initialize database manager
    db_manager = DatabaseManager(database_url)

    # Create tables
    db_manager.create_tables()
    print("✅ Database tables created")

    # Seed with sample data
    seeder = DataSeeder(db_manager)
    seeder.seed_sample_data()

    return db_manager


# Package exports
__all__ = ["DataSeeder", "DataRepository", "setup_database"]
