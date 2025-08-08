#!/usr/bin/env python3
"""
Model Selection Demo for Togai LLM Analytics

This script demonstrates how to use different OpenAI models
with the LLM recommendation engine.
"""

import os
import sys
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
        setup_database,
        SalesAnalyzerPydantic,
        LLMRecommendationEngine,
    )

    print("✅ Successfully imported togai_llm_analytics")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)


def demonstrate_model_selection():
    """Demonstrate different OpenAI models and their capabilities"""
    print("🚀 OpenAI Model Selection Demo")
    print("=" * 60)

    # Setup database
    print("\n📊 Setting up database...")
    database_url = "sqlite:///./examples_analytics.db"
    db_manager = setup_database(database_url)

    # Available models
    available_models = [
        {
            "name": "gpt-4o-mini",
            "description": "Fast, cost-effective, production-ready",
            "best_for": "High-volume analytics, production applications",
            "speed": "Fast",
            "cost": "Low",
        },
        {
            "name": "gpt-4o",
            "description": "Most powerful reasoning capabilities",
            "best_for": "Complex strategic analysis, detailed insights",
            "speed": "Medium",
            "cost": "High",
        },
        {
            "name": "gpt-4-turbo",
            "description": "Good balance of speed and capability",
            "best_for": "Balanced analysis, mid-scale operations",
            "speed": "Medium",
            "cost": "Medium",
        },
        {
            "name": "gpt-3.5-turbo",
            "description": "Fastest, most cost-effective option",
            "best_for": "Rapid insights, basic recommendations",
            "speed": "Very Fast",
            "cost": "Very Low",
        },
    ]

    print("\n🤖 Available OpenAI Models:")
    print("-" * 60)
    for i, model in enumerate(available_models, 1):
        print(f"{i}. {model['name']}")
        print(f"   📋 {model['description']}")
        print(f"   🎯 Best for: {model['best_for']}")
        print(f"   ⚡ Speed: {model['speed']} | 💰 Cost: {model['cost']}")
        print()

    # Test model selection
    print("🧪 Testing Model Selection:")
    print("-" * 60)

    # Test with default model (gpt-4o-mini)
    test_model = "gpt-4o-mini"
    print(f"\n🔬 Testing {test_model}...")

    try:
        # Initialize LLM engine with specific model
        llm_engine = LLMRecommendationEngine(model=test_model)

        # Show model information
        model_info = llm_engine.get_model_info()
        print(f"📋 Model: {model_info['model']}")
        print(f"🔧 Description: {model_info['description']}")
        print(f"🎯 Use case: {model_info['use_case']}")
        print(f"⚡ Speed: {model_info['speed']} | 💰 Cost: {model_info['cost']}")
        print(f"✅ Available: {model_info['available']}")

        if llm_engine.available:
            # Test with analytics data
            analyzer = SalesAnalyzerPydantic(
                db_manager=db_manager, llm_engine=llm_engine
            )

            print(f"\n📊 Sample Analytics Data:")
            print(f"   💰 Revenue: ${analyzer.total_revenue:,.2f}")
            print(f"   👥 Customers: {analyzer.total_customers}")
            print(f"   🛒 Sales: {analyzer.total_sales}")

            # Get AI recommendations
            print(f"\n🤖 AI Recommendations from {test_model}:")
            recommendations = analyzer.llm_recommendations

            if recommendations.get("status") == "success":
                # Show sample insights (truncated for demo)
                revenue_insight = recommendations.get("revenue_insights", "N/A")[:200]
                growth_opportunity = recommendations.get("growth_opportunities", "N/A")[
                    :200
                ]

                print(f"💡 Revenue Insight: {revenue_insight}...")
                print(f"🚀 Growth Opportunity: {growth_opportunity}...")
            else:
                print(f"❌ Error: {recommendations.get('error', 'Unknown error')}")
        else:
            print("⚠️  LLM not available - check OPENAI_API_KEY environment variable")

    except Exception as e:
        print(f"❌ Error testing {test_model}: {e}")

    # Show how to programmatically list all supported models
    print(f"\n📚 Programmatic Model Information:")
    print("-" * 60)
    supported_models = LLMRecommendationEngine.list_supported_models()

    for model_name, model_data in supported_models.items():
        print(f"🤖 {model_name}: {model_data['description']}")

    # Model selection guidance
    print(f"\n💡 Model Selection Guidance:")
    print("-" * 60)
    print("🏭 For Production Apps:")
    print("   ✅ Use: gpt-4o-mini (best balance of speed, cost, and quality)")
    print("   📈 Benefits: Fast response, low cost, good insights")

    print("\n🧠 For Complex Analysis:")
    print("   ✅ Use: gpt-4o (most powerful reasoning)")
    print("   📈 Benefits: Deep insights, strategic recommendations")

    print("\n⚡ For Rapid Processing:")
    print("   ✅ Use: gpt-3.5-turbo (fastest, cheapest)")
    print("   📈 Benefits: Quick results, minimal cost")

    print("\n⚖️  For Balanced Operations:")
    print("   ✅ Use: gpt-4-turbo (good middle ground)")
    print("   📈 Benefits: Decent speed and capability")

    # Code examples
    print(f"\n💻 Code Examples:")
    print("-" * 60)
    print("# Initialize with different models:")
    print('llm_fast = LLMRecommendationEngine(model="gpt-4o-mini")')
    print('llm_powerful = LLMRecommendationEngine(model="gpt-4o")')
    print('llm_quick = LLMRecommendationEngine(model="gpt-3.5-turbo")')
    print()
    print("# Get model information:")
    print("model_info = llm_fast.get_model_info()")
    print("print(f\"Using: {model_info['model']} - {model_info['description']}\")")
    print()
    print("# List all supported models:")
    print("models = LLMRecommendationEngine.list_supported_models()")
    print("for name, info in models.items():")
    print("    print(f\"{name}: {info['description']}\")")


def main():
    """Main demo function"""
    try:
        demonstrate_model_selection()
        print(f"\n✅ Model Selection Demo Completed Successfully!")

    except KeyboardInterrupt:
        print(f"\n⏹️  Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
