#!/usr/bin/env python3
"""
Basic Usage Example for Togai LLM Analytics

This example demonstrates the basic functionality of the analytics package,
showing how to use all three class approaches and generate AI recommendations.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add the package to the Python path for development
package_root = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(package_root))

# Load environment variables (you can create a .env file with OPENAI_API_KEY)
load_dotenv()

# Import the analytics package
try:
    from togai_llm_analytics import (
        setup_database,
        SalesAnalyzerRegular,
        SalesAnalyzerDataclass,
        SalesAnalyzerPydantic,
        LLMRecommendationEngine,
    )

    print("✅ Successfully imported togai_llm_analytics")
except ImportError as e:
    print(f"❌ Import error: {e}")
    print(
        "Make sure you have installed the package or are running from the correct directory"
    )
    sys.exit(1)


def main():
    """Main example function"""
    print("🚀 Togai LLM Analytics - Basic Usage Example")
    print("=" * 60)

    # 1. Set up database with sample data
    print("\n📊 Setting up database...")
    database_url = "sqlite:///./examples_analytics.db"
    db_manager = setup_database(database_url)
    print(f"✅ Database setup complete: {database_url}")

    # 2. Initialize LLM engine with model selection
    print("\n🤖 Initializing LLM engine...")

    # You can choose different OpenAI models:
    # - "gpt-4o-mini" (default, fast and cost-effective)
    # - "gpt-4o" (more powerful, higher cost)
    # - "gpt-4-turbo" (good balance)
    # - "gpt-3.5-turbo" (fastest, lowest cost)

    model_name = "gpt-4o-mini"  # Change this to test different models
    llm_engine = LLMRecommendationEngine(model=model_name)

    print(f"📋 Using model: {model_name}")

    if llm_engine.available:
        print("✅ LLM engine ready for AI recommendations")
        test_result = llm_engine.test_api_connection()
        print(f"🔍 Connection test: {test_result['status']}")
    else:
        print("⚠️  LLM engine not available - check OPENAI_API_KEY environment variable")

    print("\n" + "=" * 60)
    print("📈 DEMONSTRATING ALL THREE APPROACHES")
    print("=" * 60)

    # 3. Test Regular Class Approach
    print("\n1️⃣  REGULAR CLASS ANALYTICS:")
    print("-" * 40)

    try:
        analyzer_regular = SalesAnalyzerRegular(db_manager, llm_engine)

        print(f"📊 Analytics Results:")
        print(f"  💰 Total Revenue: ${analyzer_regular.total_revenue:,.2f}")
        print(f"  👥 Total Customers: {analyzer_regular.total_customers}")
        print(f"  🛒 Total Sales: {analyzer_regular.total_sales}")
        print(f"  📈 Average Order Value: ${analyzer_regular.average_order_value:.2f}")
        print(f"  🏆 Top Product: {analyzer_regular.top_product.get('product', 'N/A')}")
        print(f"  👑 Customer Tiers: {analyzer_regular.customer_tier_distribution}")

        # Export analytics
        filename = analyzer_regular.export_analytics("example_regular_analytics.json")
        print(f"📁 Exported to: {filename}")

    except Exception as e:
        print(f"❌ Regular class error: {e}")

    # 4. Test Dataclass Approach
    print("\n2️⃣  DATACLASS ANALYTICS:")
    print("-" * 40)

    try:
        analyzer_dataclass = SalesAnalyzerDataclass(db_manager, llm_engine)

        print(f"📊 Analytics Results:")
        print(f"  💰 Total Revenue: ${analyzer_dataclass.total_revenue:,.2f}")
        print(f"  👥 Total Customers: {analyzer_dataclass.total_customers}")
        print(f"  🛒 Total Sales: {analyzer_dataclass.total_sales}")
        print(
            f"  📈 Average Order Value: ${analyzer_dataclass.average_order_value:.2f}"
        )
        print(
            f"  🏆 Top Product: {analyzer_dataclass.top_product.get('product', 'N/A')}"
        )

        # Show product summary
        print("📦 Product Summary:")
        for i, product in enumerate(analyzer_dataclass.product_summary[:3], 1):
            print(
                f"  {i}. {product['product']}: ${product['revenue']:,.2f} ({product['quantity']} units)"
            )

        # Export analytics
        filename = analyzer_dataclass.export_analytics(
            "example_dataclass_analytics.json"
        )
        print(f"📁 Exported to: {filename}")

    except Exception as e:
        print(f"❌ Dataclass error: {e}")

    # 5. Test Pydantic Model Approach
    print("\n3️⃣  PYDANTIC MODEL ANALYTICS:")
    print("-" * 40)

    try:
        analyzer_pydantic = SalesAnalyzerPydantic(
            db_manager=db_manager, llm_engine=llm_engine
        )

        print(f"📊 Analytics Results:")
        print(f"  💰 Total Revenue: ${analyzer_pydantic.total_revenue:,.2f}")
        print(f"  👥 Total Customers: {analyzer_pydantic.total_customers}")
        print(f"  🛒 Total Sales: {analyzer_pydantic.total_sales}")
        print(f"  📈 Average Order Value: ${analyzer_pydantic.average_order_value:.2f}")
        print(
            f"  🏆 Top Product: {analyzer_pydantic.top_product.get('product', 'N/A')}"
        )

        # Show Pydantic model features
        print(f"✨ Pydantic Features:")
        print(f"  🎯 Model has computed fields for automatic calculation")
        print(f"  🔧 Automatic validation and type checking")

        # Export analytics
        filename = analyzer_pydantic.export_analytics("example_pydantic_analytics.json")
        print(f"📁 Exported to: {filename}")

    except Exception as e:
        print(f"❌ Pydantic model error: {e}")

    # 6. Show AI Recommendations (if available)
    if llm_engine.available:
        print("\n🤖 AI RECOMMENDATIONS SAMPLE:")
        print("-" * 40)

        try:
            recommendations = analyzer_regular.llm_recommendations
            if "revenue_insights" in recommendations:
                print("💡 Revenue Insights:")
                insights = (
                    recommendations["revenue_insights"][:200] + "..."
                    if len(recommendations["revenue_insights"]) > 200
                    else recommendations["revenue_insights"]
                )
                print(f"   {insights}")

            if "growth_opportunities" in recommendations:
                print("\n🚀 Growth Opportunities:")
                growth = (
                    recommendations["growth_opportunities"][:200] + "..."
                    if len(recommendations["growth_opportunities"]) > 200
                    else recommendations["growth_opportunities"]
                )
                print(f"   {growth}")

        except Exception as e:
            print(f"❌ AI recommendations error: {e}")

    # 7. Cleanup
    print("\n" + "=" * 60)
    print("🧹 CLEANUP")
    print("=" * 60)

    try:
        db_manager.close_engine()
        print("✅ Database connection closed")
    except Exception as e:
        print(f"⚠️  Database cleanup warning: {e}")

    print("\n✅ EXAMPLE COMPLETED SUCCESSFULLY!")
    print("\n📁 Generated Files:")
    print("  - example_regular_analytics.json")
    print("  - example_dataclass_analytics.json")
    print("  - example_pydantic_analytics.json")
    print("  - examples_analytics.db")

    print("\n🎯 Next Steps:")
    print("  1. Check the generated JSON files for detailed analytics")
    print("  2. Try the advanced_features.py example")
    print("  3. Set OPENAI_API_KEY for AI recommendations")


if __name__ == "__main__":
    main()
