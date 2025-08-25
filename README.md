# Togai LLM Analytics

[![Tests](https://img.shields.io/badge/tests-5%20passed-brightgreen)](https://github.com/togai/togai-llm-analytics)[![Coverage](https://img.shields.io/badge/coverage-27%25-orange)](https://github.com/togai/togai-llm-analytics)[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/downloads/)[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)[![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)[![Linting](https://img.shields.io/badge/linting-ruff-261230.svg)](https://github.com/astral-sh/ruff)[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%2B-red)](https://www.sqlalchemy.org/)[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991)](https://openai.com/)[![Pydantic](https://img.shields.io/badge/Pydantic-v2-FF6B6B)](https://pydantic.dev/)

A modern Python analytics package demonstrating SQLAlchemy ORM, different Python class approaches, and OpenAI LLM integration for intelligent business insights.

## 🎯 Features

- **Three Python Class Approaches**: Compare Regular classes, Dataclasses, and Pydantic models
- **SQLAlchemy ORM Integration**: Modern database operations with relationships
- **OpenAI LLM Integration**: AI-powered business recommendations using GPT models
- **Repository Pattern**: Clean data access layer
- **Type Safety**: Full type hints and validation
- **Export Functionality**: JSON export with analytics and AI insights

## 📦 Installation

### From PyPI (when published)
```bash
pip install togai-llm-analytics
```

### Development Installation
```bash
# Clone the repository
git clone https://github.com/togai/togai-llm-analytics.git
cd togai-llm-analytics

# Install in development mode
pip install -e .

# Or install with all optional dependencies
pip install -e ".[dev,docs,examples]"
```

## 🚀 Quick Start

### Basic Usage

```python
import os
from togai_llm_analytics import (
    setup_database,
    SalesAnalyzerRegular,
    SalesAnalyzerDataclass, 
    SalesAnalyzerPydantic,
    LLMRecommendationEngine
)

# Set up database with sample data (automatically creates and seeds)
db_manager = setup_database("sqlite:///analytics.db")

# Initialize LLM engine (works without API key in mock mode)
llm_engine = LLMRecommendationEngine()

# Create analytics instances using different approaches
analyzer_regular = SalesAnalyzerRegular(db_manager, llm_engine)
analyzer_dataclass = SalesAnalyzerDataclass(db_manager, llm_engine)
analyzer_pydantic = SalesAnalyzerPydantic(db_manager=db_manager, llm_engine=llm_engine)

# Get analytics results
print(f"Total Revenue: ${analyzer_regular.total_revenue:,.2f}")
print(f"Total Customers: {analyzer_regular.total_customers}")
print(f"Top Product: {analyzer_regular.top_product['product']}")
print(f"Customer Tiers: {analyzer_regular.customer_tier_distribution}")

# Export analytics with AI recommendations (if API key available)
analyzer_regular.export_analytics("my_analytics.json")
```

### Environment Setup

Create a `.env` file with your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-api-key-here
```

## 🏗️ Architecture

### Package Structure

```
togai_llm_analytics/
├── models/          # SQLAlchemy data models
├── database/        # Repository pattern and data seeding
├── analytics/       # Three different class approaches
│   ├── regular.py           # Traditional Python class
│   ├── dataclass_impl.py    # Modern dataclass approach
│   └── pydantic_impl.py     # Pydantic model with validation
└── llm/            # OpenAI LLM integration
```

### Class Comparison

| Approach          | Pros                                  | Cons                       | Performance | Best For                           |
| ----------------- | ------------------------------------- | -------------------------- | ----------- | ---------------------------------- |
| **Regular Class** | Simple, explicit, familiar            | Manual property definition | ~0.008s     | Small projects, learning           |
| **Dataclass**     | Automatic `__init__`, clean syntax    | Less validation            | ~0.004s     | Medium projects, rapid development |
| **Pydantic**      | Automatic validation, computed fields | Dependency overhead        | ~0.004s     | Production, API development        |

*Performance based on average execution time over 5 iterations*

## 📊 Analytics Features

### Core Metrics
- Total Revenue
- Customer Count
- Sales Transactions
- Average Order Value
- Customer Tier Distribution
- Product Performance Summary

### AI-Powered Insights
- Revenue optimization recommendations
- Customer retention strategies
- Product portfolio suggestions
- Risk factor analysis
- Growth opportunity identification

## 🤖 LLM Integration

The package integrates with OpenAI's GPT models to provide intelligent business recommendations based on **real database analytics**. Here's how it works:

### 📊 **How LLM Recommendations Work**

#### 1. **Data Collection & Analysis**
```python
from togai_llm_analytics import LLMRecommendationEngine

### Quick Example

```python
from togai_llm_analytics import LLMRecommendationEngine

# Choose your preferred OpenAI model:
# - "gpt-4o-mini": Fast, cost-effective (recommended for production)
# - "gpt-4o": Most powerful reasoning, higher cost
# - "gpt-4-turbo": Good balance of speed and capability
# - "gpt-3.5-turbo": Fastest, cheapest option

llm = LLMRecommendationEngine(model="gpt-4o-mini")

# Generate recommendations from analytics data
recommendations = llm.generate_recommendations({
    "total_revenue": 10000,
    "total_customers": 50,
    "top_product": {"product": "Laptop", "revenue": 5000}
})

print(recommendations["revenue_insights"])
print(recommendations["growth_opportunities"])
```

### 🎯 **Model Selection Guide**

| Model           | Speed     | Cost     | Best For                                      |
| --------------- | --------- | -------- | --------------------------------------------- |
| `gpt-4o-mini`   | Fast      | Low      | Production apps, high-volume analysis         |
| `gpt-4o`        | Medium    | High     | Complex strategic analysis, detailed insights |
| `gpt-4-turbo`   | Medium    | Medium   | Balanced analysis, mid-scale operations       |
| `gpt-3.5-turbo` | Very Fast | Very Low | Rapid insights, basic recommendations         |

```python
# Get model information programmatically
llm = LLMRecommendationEngine(model="gpt-4o-mini")
model_info = llm.get_model_info()
print(f"Using: {model_info['model']} - {model_info['description']}")
```


#### 2. **LLM Processing Pipeline**

When you call `generate_recommendations()`, the system:

1. **📋 Creates Structured Prompt**: Formats your database analytics into a business analysis prompt
2. **🤖 Sends to OpenAI**: Uses GPT-4o-mini to analyze the data patterns  
3. **🧠 AI Analysis**: The LLM identifies trends, risks, and opportunities
4. **📊 Structured Response**: Returns categorized business recommendations

#### 3. **AI-Generated Business Insights**

The LLM analyzes your actual data and provides:

```python
print(recommendations["revenue_insights"])
# Output: "With $10,000 revenue from 50 customers, your average customer 
#          value is $200. Consider upselling strategies..."

print(recommendations["product_recommendations"])  
# Output: "Laptop generates 50% of revenue. Expand laptop accessories 
#          and related products to increase average order value..."

print(recommendations["risk_factors"])
# Output: "High customer concentration risk with only 50 customers. 
#          Diversification strategies recommended..."
```

### 🔄 **Complete Workflow Example**

```python
from togai_llm_analytics import setup_database, SalesAnalyzerPydantic, LLMRecommendationEngine

# 1. Connect to your actual database
db_manager = setup_database("sqlite:///your_business_data.db")

# 2. Initialize LLM with your OpenAI API key
llm_engine = LLMRecommendationEngine()

# 3. Create analyzer that queries real database
analyzer = SalesAnalyzerPydantic(db_manager=db_manager, llm_engine=llm_engine)

# 4. Analytics are computed from actual database queries
print(f"Real Revenue: ${analyzer.total_revenue}")  # SQL: SELECT SUM(amount) FROM sales
print(f"Real Customers: {analyzer.total_customers}")  # SQL: SELECT COUNT(*) FROM customers

# 5. LLM receives this REAL data and generates business insights
ai_insights = analyzer.llm_recommendations
print(ai_insights["growth_opportunities"])  # AI analysis of your actual business data
```

### 🎯 **Key Points**

- **✅ Real Data**: LLM analyzes actual database metrics, not mock data
- **✅ Business Context**: AI understands your specific business performance  
- **✅ Actionable Insights**: Recommendations are tailored to your actual situation
- **✅ Multiple Categories**: Revenue, products, customers, marketing, risks, growth
- **✅ Graceful Fallback**: Works without API key (returns analytics only)

### 📚 Detailed Documentation

For a comprehensive explanation of how LLM recommendations work, including workflow diagrams and implementation details, see:

**[📖 How LLM Recommendations Work](docs/HOW_LLM_RECOMMENDATIONS_WORK.md)**

This document covers:
- Complete workflow with Mermaid diagrams
- Data collection and processing pipeline
- AI analysis and prompt engineering
- Real vs mock data comparison
- Implementation examples and best practices

## 🖥️ Command-Line Interface

The package includes a powerful CLI tool for running analytics:

```bash
# Run analytics with specific approach
togai-analytics --approach pydantic --output report.json

# Choose different LLM models for analysis
togai-analytics --llm-model gpt-4o-mini --output fast_analysis.json
togai-analytics --llm-model gpt-4o --output detailed_analysis.json
togai-analytics --llm-model gpt-3.5-turbo --output quick_analysis.json

# Compare all approaches with performance testing
togai-analytics --all-approaches --performance-test

# Run without LLM integration
togai-analytics --skip-llm --approach dataclass

# Package management
togai-analytics --clean              # Clean all workspace artifacts
togai-analytics --clean-reports      # Clean only reports and temp files
togai-analytics --build-dist         # Build distribution packages
```

### CLI Options

- `--database`: Database URL (default: sqlite:///analytics.db)
- `--output`: Output JSON file for results
- `--approach`: Choose regular, dataclass, or pydantic
- `--all-approaches`: Test all three approaches
- `--performance-test`: Compare performance between approaches
- `--llm-model`: Choose OpenAI model (gpt-4o-mini, gpt-4o, gpt-4-turbo, gpt-3.5-turbo)
- `--skip-llm`: Disable LLM recommendations
- `--verbose`: Enable detailed output
- `--clean`: Clean package workspace (remove build artifacts, reports, temp files)
- `--build-dist`: Build distribution files (wheel and source distribution)
- `--clean-reports`: Clean only analytics reports and temporary databases

## 🧪 Examples

See the `examples/` directory for comprehensive usage examples:

- `basic_usage.py` - Complete analytics workflow with all three approaches
- `advanced_features.py` - Performance comparison and detailed AI analysis
- `demo.py` - Quick demonstration script showing package capabilities

### Running Examples

```bash
# Quick demo
python demo.py

# Complete basic usage example with model selection
python examples/basic_usage.py

# Advanced features with performance comparison  
python examples/advanced_features.py

# OpenAI model selection demonstration
python examples/model_selection_demo.py
```

## 🧪 Development

### Setup Development Environment

```bash
# Clone and install in development mode
git clone https://github.com/togai/togai-llm-analytics.git
cd togai-llm-analytics
pip install -e ".[dev]"

# Or use our modern development workflow with Makefile
make install-dev     # Install with development dependencies
make test           # Run tests with coverage
make format         # Format code with Black and Ruff
make lint           # Run linting with Ruff and MyPy
make all            # Complete development cycle
```

### Modern Development Workflow

This project uses a comprehensive **Makefile** with 15+ targets for complete development lifecycle:

```bash
# Environment Management
make venv           # Create virtual environment using UV
make install        # Install package in development mode
make install-dev    # Install with development dependencies
make install-examples # Install optional LLM dependencies

# Code Quality & Testing
make test           # Run tests with pytest and coverage
make format         # Format code with Black and Ruff
make lint           # Run linting with Ruff and MyPy (developer-friendly)
make examples       # Run all example files

# Distribution & Deployment
make build          # Build distribution packages (wheel + sdist)
make dist           # Build and check distribution packages with twine
make install-dist   # Install distribution to new venv for testing
make test-dist      # Test the installed distribution package

# Maintenance
make clean          # Clean up build artifacts, caches, and temporary files
make all            # Run full development cycle (format, lint, test, build)
make help           # Display all available targets with descriptions
```

### Running Tests

```bash
# Run all tests with our Makefile
make test

# Or use pytest directly
pytest

# Run with verbose output
pytest -v

# Run with coverage (included in make test)
pytest --cov=togai_llm_analytics

# Run specific test file
pytest tests/test_basic.py
```

**Current Test Status**: ✅ 5/5 tests passing, 27% coverage

### Modern Tooling Configuration

This project uses modern Python development tools:

- **Ruff**: Fast, modern linter replacing flake8/isort (configured for errors, imports, modern Python)
- **Black**: Code formatter with 88-character line length
- **MyPy**: Type checker configured for developer-friendly experience (non-blocking)
- **Pytest**: Testing with coverage reporting
- **UV**: Fast package manager for virtual environments
- **Hatchling**: Modern build backend for distribution

**Tool Configuration Highlights**:

- Ruff focuses on critical errors while delegating formatting to Black
- MyPy configured to be permissive for rapid development (warnings only)
- All tools coordinated through comprehensive Makefile workflow
- Clean separation between code quality and development velocity

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📞 Support

- **Documentation**: [https://togai-llm-analytics.readthedocs.io/](https://togai-llm-analytics.readthedocs.io/)
- **Issues**: [GitHub Issues](https://github.com/togai/togai-llm-analytics/issues)
- **Discussions**: [GitHub Discussions](https://github.com/togai/togai-llm-analytics/discussions)

## 🎓 Educational Use

This package is designed for educational purposes to demonstrate:

- Modern Python packaging with `pyproject.toml`
- Different Python class design patterns
- SQLAlchemy ORM best practices
- AI/LLM integration in business applications
- Clean architecture and repository patterns

## 🗺️ Roadmap

- [ ] Add more analytics models (time-series, forecasting)
- [ ] Support for multiple LLM providers
- [ ] Web dashboard with Streamlit/FastAPI
- [ ] Real-time analytics with streaming data
- [ ] Advanced visualization capabilities

---

## Enhanced CLI Documentation 📖

The CLI has been significantly enhanced with package management capabilities. See detailed documentation:

- **[CLI Usage Guide](docs/CLI_USAGE_GUIDE.md)** - Comprehensive usage instructions
- **[CLI Quick Reference](docs/CLI_QUICK_REFERENCE.md)** - Essential commands cheat sheet  
- **[Enhancement Summary](docs/CLI_SUMMARY.md)** - Complete list of improvements
- **[OpenAI Setup Guide](docs/OPENAI_SETUP_GUIDE.md)** - Configure API keys for LLM features

### 📦 Distribution and Installation

For commercial distribution, client installation, and marketing strategies:

- **[Distribution & Installation Guide](docs/DISTRIBUTION_AND_INSTALLATION.md)** - Complete commercial distribution guide

### Quick CLI Examples

```bash
# Analytics with AI insights
togai-analytics --approach pydantic --llm-model gpt-4 --verbose

# Compare all approaches
togai-analytics --all-approaches --output comprehensive_analysis.json

# Package management
togai-analytics --clean              # Clean workspace
togai-analytics --build-dist         # Build distributions
togai-analytics --clean-reports      # Clean only reports

# Performance testing
togai-analytics --performance-test --verbose
```

### New Package Management Features

#### Workspace Cleaning
- **`--clean`**: Remove all build artifacts, cache files, and temporary data
- **`--clean-reports`**: Remove only analytics reports and databases
- Supports verbose output with detailed file listings

#### Distribution Building  
- **`--build-dist`**: Create wheel and source distributions
- Automatic build tool installation
- File size reporting and validation
- Clean build process (removes old artifacts)

#### Enhanced Analytics
- Improved output organization (reports saved to `reports/` directory)
- Better error handling and user feedback
- Comprehensive help and examples
- Professional argument grouping

---

## Project Structure 📁

```
togai-llm-analytics-api/
├── src/togai_llm_analytics/          # Source code (modern src/ layout)
│   ├── analytics/                    # Analytics implementations
│   ├── database/                     # Database layer
│   ├── llm/                         # LLM integration
│   ├── models/                      # Data models
│   └── cli.py                       # Enhanced CLI
├── tests/                           # Test suite
├── docs/                           # Documentation
├── reports/                        # Analytics outputs  
├── examples/                       # Example scripts
├── .github/workflows/              # CI/CD pipelines
├── .vscode/                        # VS Code configuration
└── pyproject.toml                  # Modern packaging configuration
```

## Development Workflow 🔄

```bash
# Setup development environment
git clone <repository>
cd togai-llm-analytics
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -e ".[dev]"

# Or use our modern UV-based workflow
make venv            # Create environment with UV (faster)
make install-dev     # Install development dependencies

# Development cycle with Makefile
make clean           # Clean workspace
make format          # Format code (Black + Ruff)
make lint            # Lint code (Ruff + MyPy, developer-friendly)
make test            # Run tests with coverage
make build           # Build package

# Complete workflow
make all             # Run format, lint, test, build in sequence

# CI/CD ready - GitHub Actions automatically run tests, linting, and builds on push
```

