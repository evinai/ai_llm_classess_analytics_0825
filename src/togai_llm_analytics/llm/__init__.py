"""LLM Integration for Analytics Application.

This module provides AI-powered insights and recommendatio        try:
            # Simple test call
            _ = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "Test connection"}],
                max_tokens=5,
            )
            return True OpenAI's GPT models.
The LLMRecommendationEngine integrates with the analytics data to generate
intelligent business recommendations and insights.
"""

import os
from typing import Any, ClassVar, Optional

import httpx
from openai import OpenAI


class LLMRecommendationEngine:
    """Enhanced LLM Recommendation Engine using OpenAI GPT models.

    This class provides AI-powered insights and recommendations based on
    analytics data using OpenAI's GPT models.

    Supported Models:
    - gpt-4o-mini: Fast, cost-effective, good for production (default)
    - gpt-4o: Most powerful reasoning, higher cost
    - gpt-4-turbo: Good balance of speed and capability
    - gpt-3.5-turbo: Fastest, cheapest, basic analysis
    """

    # Supported models with descriptions
    SUPPORTED_MODELS: ClassVar[dict[str, dict[str, str]]] = {
        "gpt-4o-mini": {
            "description": "Fast, cost-effective, good for production",
            "use_case": "High-volume analytics, production apps",
            "speed": "Fast",
            "cost": "Low",
        },
        "gpt-4o": {
            "description": "Most powerful reasoning, higher cost",
            "use_case": "Complex strategic analysis, detailed insights",
            "speed": "Medium",
            "cost": "High",
        },
        "gpt-4-turbo": {
            "description": "Good balance of speed and capability",
            "use_case": "Balanced analysis, mid-scale operations",
            "speed": "Medium",
            "cost": "Medium",
        },
        "gpt-3.5-turbo": {
            "description": "Fastest, cheapest, basic analysis",
            "use_case": "Rapid insights, basic recommendations",
            "speed": "Very Fast",
            "cost": "Very Low",
        },
    }

    def __init__(self, model: str = "gpt-4o-mini", api_key: Optional[str] = None):
        """Initialize the LLM engine with OpenAI client.

        Args:
            model: The OpenAI model to use (default: gpt-4o-mini)
                   Supported: gpt-4o-mini, gpt-4o, gpt-4-turbo, gpt-3.5-turbo
            api_key: OpenAI API key (if not provided, uses OPENAI_API_KEY env var)

        """
        # Validate model
        if model not in self.SUPPORTED_MODELS:
            print(f"⚠️  Warning: '{model}' is not in supported models list.")
            print(f"Supported models: {', '.join(self.SUPPORTED_MODELS.keys())}")
            print(f"Proceeding with '{model}' anyway...")

        self.model = model
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.available = False
        self.client = None

        if self.api_key:
            try:
                # Create custom HTTP client to work around OpenAI v1.54.4 'proxies' issue
                http_client = httpx.Client()

                # Initialize OpenAI client with workaround
                self.client = OpenAI(api_key=self.api_key, http_client=http_client)

                # Test the connection
                self._test_connection()
                self.available = True

                # Show model info
                model_info = self.SUPPORTED_MODELS.get(
                    self.model, {"description": "Custom model"}
                )
                print(f"🤖 LLM Engine initialized with {self.model}")
                print(f"   📋 {model_info['description']}")

            except Exception as e:
                print(f"❌ Failed to initialize OpenAI client: {e}")
                self.available = False
        else:
            print(
                "❌ No OpenAI API key found. Set OPENAI_API_KEY environment variable."
            )
            self.available = False

    def _test_connection(self):
        """Test the OpenAI API connection"""
        try:
            # Simple test call
            _ = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "Test connection"}],
                max_tokens=10,
            )
            return True
        except Exception as e:
            raise Exception(f"API connection test failed: {e}")

    def get_model_info(self) -> dict[str, Any]:
        """Get information about the current model.

        Returns:
            Dictionary with model information

        """
        model_info = self.SUPPORTED_MODELS.get(
            self.model,
            {
                "description": "Custom/Unknown model",
                "use_case": "Unknown",
                "speed": "Unknown",
                "cost": "Unknown",
            },
        )

        return {"model": self.model, "available": self.available, **model_info}

    @classmethod
    def list_supported_models(cls) -> dict[str, dict[str, str]]:
        """List all supported models with their information.

        Returns:
            Dictionary of supported models and their info

        """
        return cls.SUPPORTED_MODELS

    def generate_recommendations(
        self, analytics_data: dict[str, Any]
    ) -> dict[str, Any]:
        """Generate AI-powered recommendations based on analytics data.

        Args:
            analytics_data: Dictionary containing analytics results

        Returns:
            Dictionary with structured recommendations

        """
        if not self.available:
            return {
                "error": "LLM engine not available",
                "recommendations": "Please configure OpenAI API key for AI recommendations",
            }

        try:
            # Prepare the prompt with analytics data
            prompt = self._create_analytics_prompt(analytics_data)

            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """You are an expert business analyst and data scientist. 
                        Analyze the provided sales and customer data to generate actionable insights 
                        and recommendations. Focus on revenue optimization, customer retention, 
                        product strategy, and risk management.""",
                    },
                    {"role": "user", "content": prompt},
                ],
                max_tokens=1500,
                temperature=0.7,
            )

            # Parse and structure the response
            recommendations_text = response.choices[0].message.content

            # Structure the recommendations into categories
            recommendations = self._parse_recommendations(recommendations_text)

            return {"model_used": self.model, "status": "success", **recommendations}

        except Exception as e:
            return {
                "error": f"Failed to generate recommendations: {e!s}",
                "model_used": self.model,
                "status": "error",
            }

    def _create_analytics_prompt(self, data: dict[str, Any]) -> str:
        """Create a structured prompt for the analytics data"""
        # Extract key metrics for the prompt
        total_revenue = data.get("total_revenue", 0)
        total_customers = data.get("total_customers", 0)
        total_sales = data.get("total_sales", 0)
        top_product = data.get("top_product", {})
        customer_tiers = data.get("customer_tier_distribution", {})

        prompt = f"""
        Please analyze the following sales and customer analytics data and provide detailed recommendations:

        **Revenue Metrics:**
        - Total Revenue: ${total_revenue:,.2f}
        - Total Sales Transactions: {total_sales}
        - Total Customers: {total_customers}
        - Average Revenue per Customer: ${total_revenue/max(total_customers,1):,.2f}

        **Product Performance:**
        - Top Product: {top_product.get('product', 'N/A')}
        - Top Product Revenue: ${top_product.get('revenue', 0):,.2f}

        **Customer Distribution:**
        - Customer Tier Breakdown: {customer_tiers}

        Please provide structured recommendations in the following categories:
        1. Revenue Insights
        2. Product Recommendations  
        3. Customer Strategy
        4. Marketing Actions
        5. Risk Factors
        6. Growth Opportunities

        Format your response with clear bullet points for each category.
        """

        return prompt

    def _parse_recommendations(self, text: str) -> dict[str, str]:
        """Parse the LLM response into structured categories"""
        # Define category markers
        categories = {
            "Revenue Insights": "revenue_insights",
            "Product Recommendations": "product_recommendations",
            "Customer Strategy": "customer_strategy",
            "Marketing Actions": "marketing_actions",
            "Risk Factors": "risk_factors",
            "Growth Opportunities": "growth_opportunities",
        }

        recommendations = {}
        current_category = None
        current_content = []

        lines = text.split("\n")

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Check if this line is a category header
            category_found = False
            for category_name, category_key in categories.items():
                if category_name.lower() in line.lower() and (
                    "1." in line
                    or "2." in line
                    or "3." in line
                    or "4." in line
                    or "5." in line
                    or "6." in line
                ):
                    # Save previous category content
                    if current_category and current_content:
                        recommendations[current_category] = "\n".join(current_content)

                    # Start new category
                    current_category = category_key
                    current_content = []
                    category_found = True
                    break

            # If not a category header, add to current content
            if not category_found and current_category:
                current_content.append(line)

        # Save the last category
        if current_category and current_content:
            recommendations[current_category] = "\n".join(current_content)

        # If parsing failed, return the full text
        if not recommendations:
            recommendations["general_recommendations"] = text

        return recommendations

    def test_api_connection(self) -> dict[str, Any]:
        """Test the OpenAI API connection and return status information.

        Returns:
            Dictionary with connection test results

        """
        if not self.available:
            return {
                "status": "unavailable",
                "message": "LLM engine not initialized",
                "api_key_available": bool(self.api_key),
            }

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": "Hello! This is a connection test."}
                ],
                max_tokens=50,
            )

            return {
                "status": "success",
                "model_used": self.model,
                "response_length": len(response.choices[0].message.content),
                "api_key_available": True,
            }

        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "model_used": self.model,
                "api_key_available": bool(self.api_key),
            }


# Package exports
__all__ = ["LLMRecommendationEngine"]
