"""
Command Line Interface for Togai LLM Analytics

This module provides a CLI interface to run analytics and generate reports.
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

from . import (
    setup_database,
    SalesAnalyzerRegular,
    SalesAnalyzerDataclass,
    SalesAnalyzerPydantic,
    LLMRecommendationEngine,
)


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI"""
    parser = argparse.ArgumentParser(
        prog="togai-analytics",
        description="Togai LLM Analytics CLI - Generate business analytics with AI insights",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  togai-analytics --database analytics.db --output report.json
  togai-analytics --approach pydantic --llm-model gpt-4
  togai-analytics --all-approaches --performance-test
        """,
    )

    parser.add_argument(
        "--database",
        "-d",
        type=str,
        default="sqlite:///analytics.db",
        help="Database URL (default: sqlite:///analytics.db)",
    )

    parser.add_argument(
        "--output",
        "-o",
        type=str,
        help="Output JSON file for analytics results",
    )

    parser.add_argument(
        "--approach",
        "-a",
        choices=["regular", "dataclass", "pydantic"],
        default="regular",
        help="Analytics approach to use (default: regular)",
    )

    parser.add_argument(
        "--all-approaches",
        action="store_true",
        help="Run analytics with all three approaches",
    )

    parser.add_argument(
        "--llm-model",
        type=str,
        default="gpt-4o-mini",
        choices=["gpt-4o-mini", "gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"],
        help="LLM model to use for recommendations. Options: "
        "gpt-4o-mini (fast, cost-effective), "
        "gpt-4o (most powerful), "
        "gpt-4-turbo (balanced), "
        "gpt-3.5-turbo (fastest, cheapest). "
        "Default: gpt-4o-mini",
    )

    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="Disable LLM recommendations",
    )

    parser.add_argument(
        "--performance-test",
        action="store_true",
        help="Run performance comparison between approaches",
    )

    parser.add_argument(
        "--setup-sample-data",
        action="store_true",
        help="Set up database with sample data",
    )

    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose output",
    )

    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )

    return parser


def run_analytics(
    approach: str,
    db_manager,
    llm_engine: Optional[LLMRecommendationEngine],
    output_file: Optional[str] = None,
    verbose: bool = False,
):
    """Run analytics with the specified approach"""

    if verbose:
        print(f"🔍 Running {approach} analytics...")

    # Create analyzer based on approach
    if approach == "regular":
        analyzer = SalesAnalyzerRegular(db_manager, llm_engine)
        default_output = "analytics_regular_cli.json"
    elif approach == "dataclass":
        analyzer = SalesAnalyzerDataclass(db_manager, llm_engine)
        default_output = "analytics_dataclass_cli.json"
    elif approach == "pydantic":
        analyzer = SalesAnalyzerPydantic(db_manager=db_manager, llm_engine=llm_engine)
        default_output = "analytics_pydantic_cli.json"
    else:
        raise ValueError(f"Unknown approach: {approach}")

    # Print basic analytics
    print(f"\n📊 {approach.title()} Analytics Results:")
    print(f"  💰 Total Revenue: ${analyzer.total_revenue:,.2f}")
    print(f"  👥 Total Customers: {analyzer.total_customers}")
    print(f"  🛒 Total Sales: {analyzer.total_sales}")
    print(f"  📈 Average Order Value: ${analyzer.average_order_value:.2f}")
    print(f"  🏆 Top Product: {analyzer.top_product.get('product', 'N/A')}")

    # Export if requested
    output_filename = output_file or default_output
    if output_filename:
        exported_file = analyzer.export_analytics(output_filename)
        print(f"📁 Analytics exported to: {exported_file}")

    return analyzer


def run_performance_test(db_manager, llm_engine, verbose: bool = False):
    """Run performance comparison between all approaches"""
    import time

    if verbose:
        print("⚡ Running performance comparison...")

    approaches = ["regular", "dataclass", "pydantic"]
    results = {}

    for approach in approaches:
        if verbose:
            print(f"  Testing {approach}...")

        start_time = time.time()

        # Run multiple iterations for more accurate timing
        for _ in range(3):
            analyzer = run_analytics(approach, db_manager, llm_engine, verbose=False)
            # Access key properties to trigger computation
            _ = analyzer.total_revenue
            _ = analyzer.total_customers
            _ = analyzer.top_product

        elapsed = (time.time() - start_time) / 3
        results[approach] = elapsed

    # Display results
    print(f"\n⚡ Performance Test Results:")
    sorted_results = sorted(results.items(), key=lambda x: x[1])

    for i, (approach, time_taken) in enumerate(sorted_results, 1):
        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
        print(f"  {emoji} {approach.title()}: {time_taken:.4f}s")

    fastest = sorted_results[0][0]
    print(f"\n🏆 Fastest: {fastest.title()}")


def main():
    """Main CLI entry point"""
    parser = create_parser()
    args = parser.parse_args()

    try:
        print("🚀 Togai LLM Analytics CLI")
        print("=" * 40)

        # Set up database
        if args.verbose:
            print(f"🔗 Connecting to database: {args.database}")

        if args.setup_sample_data:
            print("📊 Setting up database with sample data...")
            db_manager = setup_database(args.database)
        else:
            from .models import DatabaseManager

            db_manager = DatabaseManager(args.database)

            # Check if database exists and has data
            try:
                from .database import DataRepository

                repo = DataRepository(db_manager)
                customers = repo.get_all_customers()
                if not customers:
                    print(
                        "⚠️  Database appears empty. Use --setup-sample-data to add sample data."
                    )
                    return 1
            except Exception:
                print(
                    "⚠️  Database not found or invalid. Use --setup-sample-data to create it."
                )
                return 1

        # Initialize LLM engine
        llm_engine = None
        if not args.no_llm:
            if args.verbose:
                print(f"🤖 Initializing LLM engine with model: {args.llm_model}")
            llm_engine = LLMRecommendationEngine(model=args.llm_model)

            if not llm_engine.available:
                print(
                    "⚠️  LLM engine not available. Set OPENAI_API_KEY for AI recommendations."
                )

        # Run analytics
        if args.performance_test:
            run_performance_test(db_manager, llm_engine, args.verbose)
        elif args.all_approaches:
            print("\n📈 Running all approaches:")
            for approach in ["regular", "dataclass", "pydantic"]:
                output_file = (
                    f"analytics_{approach}_cli.json"
                    if not args.output
                    else f"{Path(args.output).stem}_{approach}.json"
                )
                run_analytics(
                    approach, db_manager, llm_engine, output_file, args.verbose
                )
        else:
            run_analytics(
                args.approach, db_manager, llm_engine, args.output, args.verbose
            )

        # Cleanup
        if args.verbose:
            print("\n🧹 Cleaning up...")
        db_manager.close_engine()

        print("\n✅ CLI execution completed successfully!")
        return 0

    except KeyboardInterrupt:
        print("\n⚠️  Operation cancelled by user")
        return 1
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if args.verbose:
            import traceback

            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
