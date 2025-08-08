"""
Regular class implementation for sales analytics.

This module demonstrates the traditional Python class approach with
computed properties and manual initialization.
"""

import json
from typing import Dict, Any, List, Optional

from ..database import DataRepository, DatabaseManager
from ..llm import LLMRecommendationEngine


class SalesAnalyzerRegular:
    """
    Regular Python class for sales analytics with computed properties.
    Demonstrates traditional class-based approach with manual property definitions.
    """

    def __init__(
        self,
        db_manager: DatabaseManager,
        llm_engine: Optional[LLMRecommendationEngine] = None,
    ):
        """
        Initialize the sales analyzer with database and optional LLM integration.

        Args:
            db_manager: Database manager instance
            llm_engine: Optional LLM engine for AI recommendations
        """
        self.db_manager = db_manager
        self.repository = DataRepository(db_manager)
        self.llm_engine = llm_engine or LLMRecommendationEngine()

        print(f"🔍 Regular Class: Initializing with database")
        print(
            f"    🤖 LLM engine: {'Available' if self.llm_engine.available else 'Not available'}"
        )

    @property
    def total_revenue(self) -> float:
        """Calculate total revenue from all sales"""
        return self.repository.get_total_revenue()

    @property
    def total_customers(self) -> int:
        """Get total number of customers"""
        customers = self.repository.get_all_customers()
        return len(customers)

    @property
    def total_sales(self) -> int:
        """Get total number of sales transactions"""
        sales = self.repository.get_all_sales()
        return len(sales)

    @property
    def average_order_value(self) -> float:
        """Calculate average order value"""
        if self.total_sales == 0:
            return 0.0
        return self.total_revenue / self.total_sales

    @property
    def customer_tier_distribution(self) -> Dict[str, int]:
        """Get distribution of customers by tier"""
        return self.repository.get_customer_tier_distribution()

    @property
    def top_product(self) -> Dict[str, Any]:
        """Get the top-selling product by revenue"""
        products = self.repository.get_product_revenue_summary()
        return products[0] if products else {}

    @property
    def product_summary(self) -> List[Dict[str, Any]]:
        """Get summary of all products by revenue"""
        return self.repository.get_product_revenue_summary()

    @property
    def llm_recommendations(self) -> Dict[str, Any]:
        """Generate AI-powered recommendations using LLM"""
        if not self.llm_engine.available:
            return {"error": "LLM engine not available"}

        # Prepare analytics data for LLM
        analytics_data = {
            "total_revenue": self.total_revenue,
            "total_customers": self.total_customers,
            "total_sales": self.total_sales,
            "average_order_value": self.average_order_value,
            "customer_tier_distribution": self.customer_tier_distribution,
            "top_product": self.top_product,
            "product_summary": self.product_summary[:3],  # Top 3 products
        }

        return self.llm_engine.generate_recommendations(analytics_data)

    def export_analytics(self, filename: str = "analytics_regular.json") -> str:
        """
        Export complete analytics with LLM recommendations to JSON file.

        Args:
            filename: Output filename

        Returns:
            Path to the exported file
        """
        analytics_data = {
            "analyzer_type": "Regular Class",
            "total_revenue": self.total_revenue,
            "total_customers": self.total_customers,
            "total_sales": self.total_sales,
            "average_order_value": self.average_order_value,
            "customer_tier_distribution": self.customer_tier_distribution,
            "top_product": self.top_product,
            "product_summary": self.product_summary,
            "llm_recommendations": self.llm_recommendations,
        }

        with open(filename, "w") as f:
            json.dump(analytics_data, f, indent=2, default=str)

        print(f"💾 Regular: Complete analytics saved to {filename}")
        return filename


__all__ = ["SalesAnalyzerRegular"]
