#!/usr/bin/env python3
"""
Quick Demo Script - Togai LLM Analytics Package

This script demonstrates the completed analytics package with all features.
Run this to see the package in action!
"""

import sys
from pathlib import Path

# Add the package to the Python path for development
package_root = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(package_root))


def demo():
    """Quick demonstration of the package capabilities"""

    # Get the examples directory path
    examples_dir = Path(__file__).parent

    print("🚀 TOGAI LLM ANALYTICS - PACKAGE DEMO")
    print("=" * 50)

    try:
        from togai_llm_analytics import (
            LLMRecommendationEngine,
            SalesAnalyzerDataclass,
            SalesAnalyzerPydantic,
            SalesAnalyzerRegular,
            setup_database,
        )

        print("✅ Package imported successfully!")
    except ImportError as e:
        print(f"❌ Import failed: {e}")
        return

    # Setup - create demo database in examples folder
    demo_db_path = examples_dir / "demo.db"
    print(f"\n📊 Setting up demo database at: {demo_db_path}")
    db_manager = setup_database(f"sqlite:///{demo_db_path}")
    llm_engine = LLMRecommendationEngine()

    print(f"✅ Database ready with sample data")
    print(f"🤖 LLM engine: {'Available' if llm_engine.available else 'Mock mode'}")

    # Quick analytics demo
    print("\n📈 ANALYTICS DEMO:")
    print("-" * 30)

    # Test Pydantic (fastest and most modern)
    analyzer = SalesAnalyzerPydantic(db_manager=db_manager, llm_engine=llm_engine)

    print(f"💰 Total Revenue: ${analyzer.total_revenue:,.2f}")
    print(f"👥 Customers: {analyzer.total_customers}")
    print(f"🛒 Sales: {analyzer.total_sales}")
    print(f"📊 Avg Order: ${analyzer.average_order_value:.2f}")
    print(f"🏆 Top Product: {analyzer.top_product.get('product', 'N/A')}")

    # Export demo - save in examples folder
    demo_analytics_path = examples_dir / "demo_analytics.json"
    filename = analyzer.export_analytics(str(demo_analytics_path))
    print(f"\n💾 Analytics exported to: {filename}")

    # Cleanup
    db_manager.close_engine()

    print("\n🎯 DEMO COMPLETE!")
    print(f"\n📁 Files created in examples folder:")
    print(f"  🗄️  {demo_db_path}")
    print(f"  📊 {demo_analytics_path}")
    print("\nTry these commands:")
    print("  📦 pip install -e .")
    print("  🖥️  togai-analytics --help")
    print("  🐍 python examples/basic_usage.py")
    print("  🧪 pytest tests/")


if __name__ == "__main__":
    demo()
