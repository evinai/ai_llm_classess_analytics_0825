#!/usr/bin/env python3
"""
Advanced Features Example for Togai LLM Analytics

This example demonstrates advanced features including:
- Custom database setup
- Performance comparison between approaches
- Detailed LLM configuration
- Custom analytics workflows
"""

import os
import sys
import time
from pathlib import Path
from dotenv import load_dotenv

# Add the package to the Python path for development
package_root = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(package_root))

# Load environment variables
load_dotenv()

# Import the analytics package
try:
    from togai_llm_analytics import (
        DatabaseManager,
        DataSeeder,
        DataRepository,
        SalesAnalyzerRegular,
        SalesAnalyzerDataclass,
        SalesAnalyzerPydantic,
        LLMRecommendationEngine,
        Customer,
        Sale,
    )

    print("✅ Successfully imported togai_llm_analytics")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)


def setup_custom_database():
    """Set up a custom database with additional sample data"""
    print("🔧 Setting up custom database...")

    # Use in-memory SQLite for speed
    db_manager = DatabaseManager("sqlite:///:memory:")
    db_manager.create_tables()

    # Add custom sample data
    seeder = DataSeeder(db_manager)
    seeder.seed_sample_data()

    # Add additional customers and sales for more interesting analytics
    session = db_manager.get_session()
    try:
        # Add more customers
        additional_customers = [
            {"name": "Frank Wilson", "email": "frank@example.com", "tier": "gold"},
            {"name": "Grace Lee", "email": "grace@example.com", "tier": "platinum"},
            {"name": "Henry Clark", "email": "henry@example.com", "tier": "bronze"},
        ]

        customers = []
        for customer_data in additional_customers:
            customer = Customer(**customer_data)
            session.add(customer)
            customers.append(customer)

        session.commit()  # Get customer IDs

        # Add more sales
        additional_sales = [
            {
                "customer_id": customers[0].id,
                "product": "Smart Watch",
                "quantity": 1,
                "price": 299.99,
            },
            {
                "customer_id": customers[0].id,
                "product": "Wireless Earbuds",
                "quantity": 2,
                "price": 99.99,
            },
            {
                "customer_id": customers[1].id,
                "product": "Gaming Laptop",
                "quantity": 1,
                "price": 2499.99,
            },
            {
                "customer_id": customers[1].id,
                "product": "Mechanical Keyboard",
                "quantity": 1,
                "price": 159.99,
            },
            {
                "customer_id": customers[2].id,
                "product": "USB Cable",
                "quantity": 5,
                "price": 9.99,
            },
        ]

        for sale_data in additional_sales:
            sale = Sale(**sale_data)
            session.add(sale)

        session.commit()
        print(
            f"✅ Custom database ready with {session.query(Customer).count()} customers and {session.query(Sale).count()} sales"
        )

    except Exception as e:
        session.rollback()
        print(f"❌ Error setting up custom data: {e}")
        raise
    finally:
        session.close()

    return db_manager


def performance_comparison(db_manager, llm_engine, iterations=5):
    """Compare performance of all three approaches"""
    print(f"\n⚡ PERFORMANCE COMPARISON ({iterations} iterations)")
    print("-" * 50)

    # Warmup
    print("🔥 Warming up...")
    SalesAnalyzerRegular(db_manager, llm_engine).total_revenue
    SalesAnalyzerDataclass(db_manager, llm_engine).total_revenue
    SalesAnalyzerPydantic(db_manager=db_manager, llm_engine=llm_engine).total_revenue

    results = {}

    # Test Regular Class
    print("📊 Testing Regular Class...")
    start_time = time.time()
    for _ in range(iterations):
        analyzer = SalesAnalyzerRegular(db_manager, llm_engine)
        _ = analyzer.total_revenue
        _ = analyzer.total_customers
        _ = analyzer.average_order_value
        _ = analyzer.top_product
    regular_time = (time.time() - start_time) / iterations
    results["Regular Class"] = regular_time

    # Test Dataclass
    print("📊 Testing Dataclass...")
    start_time = time.time()
    for _ in range(iterations):
        analyzer = SalesAnalyzerDataclass(db_manager, llm_engine)
        _ = analyzer.total_revenue
        _ = analyzer.total_customers
        _ = analyzer.average_order_value
        _ = analyzer.top_product
    dataclass_time = (time.time() - start_time) / iterations
    results["Dataclass"] = dataclass_time

    # Test Pydantic
    print("📊 Testing Pydantic...")
    start_time = time.time()
    for _ in range(iterations):
        analyzer = SalesAnalyzerPydantic(db_manager=db_manager, llm_engine=llm_engine)
        _ = analyzer.total_revenue
        _ = analyzer.total_customers
        _ = analyzer.average_order_value
        _ = analyzer.top_product
    pydantic_time = (time.time() - start_time) / iterations
    results["Pydantic"] = pydantic_time

    # Display results
    print(f"\n📈 Performance Results (average over {iterations} iterations):")
    sorted_results = sorted(results.items(), key=lambda x: x[1])

    for i, (approach, avg_time) in enumerate(sorted_results, 1):
        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
        print(f"  {emoji} {approach}: {avg_time:.4f}s")

    fastest = sorted_results[0][0]
    print(f"\n🏆 Winner: {fastest}")

    return results


def detailed_llm_analysis(analyzer, approach_name):
    """Perform detailed LLM analysis"""
    print(f"\n🤖 DETAILED AI ANALYSIS - {approach_name}")
    print("-" * 50)

    if not analyzer.llm_engine.available:
        print("❌ LLM engine not available")
        return

    try:
        recommendations = analyzer.llm_recommendations

        if "error" in recommendations:
            print(f"❌ Error: {recommendations['error']}")
            return

        print(f"✅ Model used: {recommendations.get('model_used', 'Unknown')}")

        # Display each category of recommendations
        categories = {
            "revenue_insights": "💰 Revenue Insights",
            "product_recommendations": "📦 Product Recommendations",
            "customer_strategy": "👥 Customer Strategy",
            "marketing_actions": "📢 Marketing Actions",
            "risk_factors": "⚠️  Risk Factors",
            "growth_opportunities": "🚀 Growth Opportunities",
        }

        for key, title in categories.items():
            if key in recommendations and recommendations[key]:
                print(f"\n{title}:")
                content = recommendations[key]
                # Limit display to first 300 characters for readability
                if len(content) > 300:
                    content = content[:300] + "..."
                print(f"   {content}")

    except Exception as e:
        print(f"❌ LLM analysis error: {e}")


def advanced_data_analysis(db_manager):
    """Perform advanced data analysis using the repository directly"""
    print(f"\n🔍 ADVANCED DATA ANALYSIS")
    print("-" * 50)

    repository = DataRepository(db_manager)

    # Customer analysis
    customers = repository.get_all_customers()
    print(f"👥 Customer Analysis:")
    print(f"   Total Customers: {len(customers)}")

    tier_dist = repository.get_customer_tier_distribution()
    for tier, count in tier_dist.items():
        percentage = (count / len(customers)) * 100
        print(f"   {tier.title()} Tier: {count} customers ({percentage:.1f}%)")

    # Product analysis
    products = repository.get_product_revenue_summary()
    print(f"\n📦 Product Analysis:")
    print(f"   Total Products: {len(products)}")
    print(f"   Product Performance:")

    for i, product in enumerate(products[:5], 1):
        print(
            f"   {i}. {product['product']}: ${product['revenue']:,.2f} ({product['quantity']} units)"
        )

    # Revenue analysis
    total_revenue = repository.get_total_revenue()
    sales = repository.get_all_sales()

    print(f"\n💰 Revenue Analysis:")
    print(f"   Total Revenue: ${total_revenue:,.2f}")
    print(f"   Average Sale Value: ${total_revenue/len(sales):,.2f}")
    print(f"   Revenue per Customer: ${total_revenue/len(customers):,.2f}")

    # Find top customer by revenue
    customer_revenues = {}
    for sale in sales:
        customer_id = sale.customer_id
        if customer_id not in customer_revenues:
            customer_revenues[customer_id] = 0
        customer_revenues[customer_id] += sale.total_amount

    top_customer_id = max(customer_revenues, key=customer_revenues.get)
    top_customer = repository.get_customer_by_id(top_customer_id)

    print(f"\n🌟 Top Customer:")
    print(f"   Name: {top_customer.name}")
    print(f"   Email: {top_customer.email}")
    print(f"   Tier: {top_customer.tier}")
    print(f"   Total Spent: ${customer_revenues[top_customer_id]:,.2f}")


def model_comparison_demo(db_manager):
    """Demonstrate different OpenAI models with the same data"""
    print("\n🔬 MODEL COMPARISON DEMONSTRATION")
    print("=" * 60)

    # Available models for testing
    models_to_test = [
        {
            "name": "gpt-4o-mini",
            "description": "Fast & cost-effective",
            "use_case": "Production, high-volume analysis",
        },
        {
            "name": "gpt-4o",
            "description": "Most powerful reasoning",
            "use_case": "Complex strategic analysis",
        },
        {
            "name": "gpt-3.5-turbo",
            "description": "Fastest & cheapest",
            "use_case": "Basic insights, rapid processing",
        },
    ]

    print("\n📋 Available Models:")
    for i, model in enumerate(models_to_test, 1):
        print(f"   {i}. {model['name']}: {model['description']}")
        print(f"      Best for: {model['use_case']}")

    # Test with a consistent analytics dataset
    repository = DataRepository(db_manager)
    sample_data = {
        "total_revenue": repository.get_total_revenue(),
        "total_customers": len(repository.get_all_customers()),
        "total_sales": len(repository.get_all_sales()),
    }

    print(f"\n🧪 Testing with sample data:")
    print(f"   Revenue: ${sample_data['total_revenue']:,.2f}")
    print(f"   Customers: {sample_data['total_customers']}")
    print(f"   Sales: {sample_data['total_sales']}")

    # Test first model only (to avoid API costs in demo)
    test_model = models_to_test[0]
    print(f"\n🤖 Testing {test_model['name']}...")

    try:
        llm_engine = LLMRecommendationEngine(model=test_model["name"])
        if llm_engine.available:
            start_time = time.time()
            recommendations = llm_engine.generate_recommendations(sample_data)
            end_time = time.time()

            print(f"✅ Model: {test_model['name']}")
            print(f"⏱️  Response time: {end_time - start_time:.2f}s")
            print(
                f"📊 Sample insight: {recommendations.get('revenue_insights', 'N/A')[:100]}..."
            )
        else:
            print(f"⚠️  {test_model['name']} not available - check API key")
    except Exception as e:
        print(f"❌ Error testing {test_model['name']}: {e}")

    print("\n💡 Model Selection Guide:")
    print("   🚀 For production apps: gpt-4o-mini (best balance)")
    print("   🧠 For complex analysis: gpt-4o (most powerful)")
    print("   ⚡ For rapid insights: gpt-3.5-turbo (fastest)")


def main():
    """Main advanced example function"""
    print("🚀 Togai LLM Analytics - Advanced Features Example")
    print("=" * 60)

    # 1. Set up custom database
    db_manager = setup_custom_database()

    # 2. Initialize LLM engine with custom configuration
    print("\n🤖 Initializing LLM engine...")

    # Advanced model selection - choose based on your needs:
    # - "gpt-4o-mini": Fast, cost-effective, good for basic analysis
    # - "gpt-4o": Most powerful, best reasoning, higher cost
    # - "gpt-4-turbo": Good balance of speed and capability
    # - "gpt-3.5-turbo": Fastest, cheapest, basic analysis

    model_choice = "gpt-4o-mini"  # Recommended for production
    llm_engine = LLMRecommendationEngine(model=model_choice)

    print(f"📋 Selected model: {model_choice}")
    print(f"🔧 Model capabilities: Fast analysis, cost-effective")

    if llm_engine.available:
        print("✅ LLM engine ready")
    else:
        print("⚠️  LLM engine not available - some features will be limited")

    # 3. Model comparison demonstration
    model_comparison_demo(db_manager)

    # 4. Performance comparison
    performance_comparison(db_manager, llm_engine)

    # 5. Advanced data analysis
    advanced_data_analysis(db_manager)

    # 6. Detailed LLM analysis for each approach
    if llm_engine.available:
        print("\n" + "=" * 60)
        print("🧠 DETAILED AI ANALYSIS")
        print("=" * 60)

        # Create one instance of each analyzer
        analyzer_regular = SalesAnalyzerRegular(db_manager, llm_engine)
        analyzer_dataclass = SalesAnalyzerDataclass(db_manager, llm_engine)
        analyzer_pydantic = SalesAnalyzerPydantic(
            db_manager=db_manager, llm_engine=llm_engine
        )

        # Detailed analysis for each
        detailed_llm_analysis(analyzer_regular, "Regular Class")
        detailed_llm_analysis(analyzer_dataclass, "Dataclass")
        detailed_llm_analysis(analyzer_pydantic, "Pydantic Model")

    # 6. Export comprehensive analytics
    print(f"\n💾 EXPORTING COMPREHENSIVE ANALYTICS")
    print("-" * 50)

    try:
        analyzer = SalesAnalyzerRegular(db_manager, llm_engine)
        filename = analyzer.export_analytics("advanced_comprehensive_analytics.json")
        print(f"✅ Comprehensive analytics exported to: {filename}")
    except Exception as e:
        print(f"❌ Export error: {e}")

    print("\n✅ ADVANCED EXAMPLE COMPLETED!")
    print("\n🎯 Key Takeaways:")
    print("  1. Performance varies between approaches")
    print("  2. All approaches produce identical analytics results")
    print("  3. AI recommendations provide valuable business insights")
    print("  4. Repository pattern enables flexible data access")


if __name__ == "__main__":
    main()
