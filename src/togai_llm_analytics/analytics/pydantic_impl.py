"""
Pydantic model implementation for sales analytics.

This module demonstrates the modern Pydantic approach with automatic
validation and computed fields using Pydantic v2.
"""

import json
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field, computed_field

from ..database import DataRepository, DatabaseManager
from ..llm import LLMRecommendationEngine


class SalesAnalyzerPydantic(BaseModel):
    """
    Pydantic model for sales analytics with automatic validation.
    Demonstrates modern validation and computed fields using Pydantic v2.
    """

    # Allow arbitrary types like DatabaseManager and LLMRecommendationEngine
    model_config = {"arbitrary_types_allowed": True}

    db_manager: DatabaseManager
    llm_engine: Optional[LLMRecommendationEngine] = Field(default=None, exclude=True)

    def model_post_init(self, __context: Any) -> None:
        """Initialize after Pydantic model creation"""
        object.__setattr__(self, "repository", DataRepository(self.db_manager))
        if self.llm_engine is None:
            object.__setattr__(self, "llm_engine", LLMRecommendationEngine())

        print(f"✨ Pydantic: Initializing with database")
        print(
            f"    🤖 LLM engine: {'Available' if self.llm_engine.available else 'Not available'}"
        )

    @computed_field
    @property
    def total_revenue(self) -> float:
        """Calculate total revenue from all sales"""
        repository = getattr(self, "repository", None) or DataRepository(
            self.db_manager
        )
        return repository.get_total_revenue()

    @computed_field
    @property
    def total_customers(self) -> int:
        """Get total number of customers"""
        repository = getattr(self, "repository", None) or DataRepository(
            self.db_manager
        )
        customers = repository.get_all_customers()
        return len(customers)

    @computed_field
    @property
    def total_sales(self) -> int:
        """Get total number of sales transactions"""
        repository = getattr(self, "repository", None) or DataRepository(
            self.db_manager
        )
        sales = repository.get_all_sales()
        return len(sales)

    @computed_field
    @property
    def average_order_value(self) -> float:
        """Calculate average order value"""
        if self.total_sales == 0:
            return 0.0
        return self.total_revenue / self.total_sales

    @computed_field
    @property
    def customer_tier_distribution(self) -> Dict[str, int]:
        """Get distribution of customers by tier"""
        repository = getattr(self, "repository", None) or DataRepository(
            self.db_manager
        )
        return repository.get_customer_tier_distribution()

    @computed_field
    @property
    def top_product(self) -> Dict[str, Any]:
        """Get the top-selling product by revenue"""
        repository = getattr(self, "repository", None) or DataRepository(
            self.db_manager
        )
        products = repository.get_product_revenue_summary()
        return products[0] if products else {}

    @computed_field
    @property
    def product_summary(self) -> List[Dict[str, Any]]:
        """Get summary of all products by revenue"""
        repository = getattr(self, "repository", None) or DataRepository(
            self.db_manager
        )
        return repository.get_product_revenue_summary()

    @computed_field
    @property
    def llm_recommendations(self) -> Dict[str, Any]:
        """Generate AI-powered recommendations using LLM"""
        llm_engine = getattr(self, "llm_engine", None) or LLMRecommendationEngine()
        if not llm_engine.available:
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

        return llm_engine.generate_recommendations(analytics_data)

    def export_analytics(self, filename: str = "analytics_pydantic.json") -> str:
        """
        Export complete analytics with LLM recommendations to JSON file.

        Args:
            filename: Output filename

        Returns:
            Path to the exported file
        """
        # Convert to dictionary including computed fields
        analytics_data = {
            "analyzer_type": "Pydantic Model",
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

        print(f"💾 Pydantic: Complete analytics saved to {filename}")
        return filename


__all__ = ["SalesAnalyzerPydantic"]
