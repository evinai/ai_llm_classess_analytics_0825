"""
Command Line Interface for Togai LLM Analytics

This module provides a CLI interface to run analytics and generate reports,
with additional package management capabilities.
"""

import argparse
import sys
import shutil
import subprocess
from pathlib import Path
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
import glob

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
  # Analytics
  togai-analytics --database analytics.db --output report.json
  togai-analytics --approach pydantic --llm-model gpt-4
  togai-analytics --all-approaches --performance-test
  
  # Package Management
  togai-analytics --clean               # Clean all workspace artifacts
  togai-analytics --clean-reports       # Clean only reports and temp files
  togai-analytics --build-dist          # Build distribution packages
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
        default="pydantic",
        help="Class implementation approach (default: pydantic)",
    )

    parser.add_argument(
        "--all-approaches",
        action="store_true",
        help="Run analytics using all class approaches",
    )

    parser.add_argument(
        "--performance-test",
        action="store_true",
        help="Run performance comparison between all approaches",
    )

    parser.add_argument(
        "--llm-model",
        default="gpt-3.5-turbo",
        help="LLM model to use for recommendations (default: gpt-3.5-turbo)",
    )

    parser.add_argument(
        "--skip-llm",
        action="store_true",
        help="Skip LLM recommendations",
    )

    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Enable verbose output",
    )

    # Package management commands
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Clean package workspace (remove build artifacts, reports, temp files)",
    )

    parser.add_argument(
        "--build-dist",
        action="store_true",
        help="Build distribution files (wheel and source distribution)",
    )

    parser.add_argument(
        "--clean-reports",
        action="store_true",
        help="Clean only analytics reports and temporary databases",
    )

    return parser


def clean_workspace(verbose: bool = False) -> None:
    """Clean the entire workspace of build artifacts and temporary files"""
    if verbose:
        print("🧹 Cleaning workspace...")

    # Patterns for files and directories to clean
    patterns_to_clean = [
        "build/",
        "dist/", 
        "*.egg-info/",
        "**/__pycache__/",
        "**/*.pyc",
        "**/*.pyo", 
        "**/*.pyd",
        ".pytest_cache/",
        ".coverage",
        "htmlcov/",
        ".mypy_cache/",
        "*.db",
        "*.json",
        ".tox/",
        "reports/*.json",
        "*.log"
    ]
    
    cleaned_items = []
    
    for pattern in patterns_to_clean:
        if pattern.endswith("/"):
            # Directory pattern
            for item in glob.glob(pattern, recursive=True):
                if os.path.exists(item) and os.path.isdir(item):
                    shutil.rmtree(item)
                    cleaned_items.append(item)
                    if verbose:
                        print(f"  Removed directory: {item}")
        else:
            # File pattern
            for item in glob.glob(pattern, recursive=True):
                if os.path.exists(item) and os.path.isfile(item):
                    os.remove(item)
                    cleaned_items.append(item)
                    if verbose:
                        print(f"  Removed file: {item}")
    
    if cleaned_items:
        print(f"✅ Cleaned {len(cleaned_items)} items from workspace")
    else:
        print("✅ Workspace is already clean")


def clean_reports(verbose: bool = False) -> None:
    """Clean only analytics reports and temporary database files"""
    if verbose:
        print("🧹 Cleaning reports and temporary files...")

    patterns_to_clean = [
        "*.json",
        "*.db",
        "reports/*.json",
        "*.log"
    ]
    
    cleaned_items = []
    
    for pattern in patterns_to_clean:
        for item in glob.glob(pattern, recursive=True):
            if os.path.exists(item) and os.path.isfile(item):
                # Skip essential files
                if item in ["pyproject.toml", "package.json"]:
                    continue
                os.remove(item)
                cleaned_items.append(item)
                if verbose:
                    print(f"  Removed: {item}")
    
    if cleaned_items:
        print(f"✅ Cleaned {len(cleaned_items)} report files")
    else:
        print("✅ No report files to clean")


def build_distribution(verbose: bool = False) -> None:
    """Build distribution packages (wheel and source distribution)"""
    if verbose:
        print("📦 Building distribution packages...")
    
    try:
        # Clean dist directory first
        if os.path.exists("dist"):
            shutil.rmtree("dist")
            if verbose:
                print("  Cleaned existing dist/ directory")
        
        # Build packages
        if verbose:
            print("  Building wheel and source distribution...")
        
        result = subprocess.run(
            [sys.executable, "-m", "build"], 
            capture_output=True, 
            text=True,
            check=True
        )
        
        if verbose and result.stdout:
            print("  Build output:")
            for line in result.stdout.strip().split('\n'):
                print(f"    {line}")
        
        # List created files
        if os.path.exists("dist"):
            dist_files = list(Path("dist").glob("*"))
            if dist_files:
                print(f"✅ Built {len(dist_files)} distribution file(s):")
                for file in dist_files:
                    file_size = file.stat().st_size / 1024  # KB
                    print(f"  📦 {file.name} ({file_size:.1f} KB)")
            else:
                print("⚠️  No distribution files found in dist/")
        else:
            print("⚠️  dist/ directory not created")
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        if verbose and e.stderr:
            print("  Error details:")
            for line in e.stderr.strip().split('\n'):
                print(f"    {line}")
        raise
    except FileNotFoundError:
        print("❌ Build tool not found. Install with: pip install build")
        print("  Or run: pip install -e .[dev]")
        raise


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
        # Save to reports directory if it exists
        reports_dir = Path("reports")
        if reports_dir.exists():
            output_filename = reports_dir / output_filename
        
        exported_file = analyzer.export_analytics(str(output_filename))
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
        # Handle package management commands first
        if args.clean:
            clean_workspace(args.verbose)
            return 0
        
        if args.clean_reports:
            clean_reports(args.verbose)
            return 0
            
        if args.build_dist:
            build_distribution(args.verbose)
            return 0

        # Handle analytics commands
        print("🚀 Togai LLM Analytics CLI")
        print("=" * 40)

        # Set up database
        if args.verbose:
            print(f"🔗 Connecting to database: {args.database}")

        db_manager = setup_database(args.database)

        # Initialize LLM engine
        llm_engine = None
        if not args.skip_llm:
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
