## Badges
[![Tests](https://img.shields.io/badge/tests-5%20passed-brightgreen)](https://github.com/evinai/ai_llm_classess_analytics_0825)
[![Coverage](https://img.shields.io/badge/coverage-27%25-orange)](https://github.com/evinai/ai_llm_classess_analytics_0825)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Linting](https://img.shields.io/badge/linting-ruff-261230.svg)](https://github.com/astral-sh/ruff)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%2B-red)](https://www.sqlalchemy.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991)](https://openai.com/)
[![Pydantic](https://img.shields.io/badge/Pydantic-v2-FF6B6B)](https://pydantic.dev/)

# Togai LLM Analytics

A modern Python analytics package demonstrating SQLAlchemy ORM, different Python class approaches, and OpenAI LLM integration for intelligent business insights.

## Overview
This package showcases three different Python class implementation patterns for analytics: Regular classes with computed properties, Dataclasses with field validation, and Pydantic models with automatic validation. All approaches integrate with SQLAlchemy ORM for database operations and OpenAI LLM for generating intelligent business recommendations.

## Key Features
- Three Python Class Approaches: Compare Regular classes, Dataclasses, and Pydantic models
- SQLAlchemy ORM Integration: Modern database operations with relationships
- OpenAI LLM Integration: AI-powered business recommendations using GPT models
- Repository Pattern: Clean data access layer with type safety and validation

## Technologies
### Frameworks
- SQLAlchemy 2.0+ / Pydantic v2 / OpenAI API

### AI/ML
- OpenAI GPT-4o-mini / LLM recommendation engine / Intelligent business insights

### Databases
- SQLite / PostgreSQL compatible / Modern ORM patterns

### Tools
- Hatchling / Black / Ruff / MyPy / Pytest / UV package manager

## Project Status
- **Status**: Production
- **Last Updated**: 0825
- **Completion**: Complete

## Quick Start
Install the package and run analytics with your choice of Python class implementation (Regular, Dataclass, or Pydantic).

## Use Cases
- LLM data analysis with comprehensive model selection and validation
- Comparison of Python class approaches (Pydantic, Dataclass, Regular)
- Reference project for best practices in Python packaging and development workflow

## Domain
Analytics and data science with a focus on demonstrating modern Python development patterns. This project serves as an educational reference for developers learning about different class implementation approaches, ORM integration, and LLM-powered analytics. Relevant for data scientists, Python developers, and teams implementing AI-enhanced business intelligence solutions.

## Deployment
Package is distributable via PyPI and supports installation from wheel or source distribution. Complete CI/CD pipeline with automated testing across Python 3.9-3.12.

## Disclaimer
This package is provided as-is for educational and demonstration purposes. OpenAI API usage requires valid API credentials and may incur costs.

## Architecture
Modern src-layout package structure with separation of concerns: analytics implementations, database repositories, LLM integration, and CLI interface. Uses Repository pattern for data access and factory pattern for class selection.

## Notes
Package has been modernized to use hatchling pyproject.toml build system, ruff linting, black formatting, mypy type checking, and comprehensive Makefile for development workflow. Includes CI workflows for linting, testing, and publishing to PyPI.

## Distribution & Packaging

- **Is this a package?** Yes
- **Distributable:** Yes
- **Installation:**
  - Via pip: `pip install togai-llm-analytics`
  - Or clone and install: `pip install -e ".[dev]"`
- **Supported Platforms:** Cross-platform (Windows, macOS, Linux)

## Installation

```bash
# From PyPI (when published)
pip install togai-llm-analytics

# Development installation
git clone https://github.com/evinai/ai_llm_classess_analytics_0825.git
cd ai_llm_classess_analytics_0825
make install-dev
```

## Usage

```bash
# CLI usage
togai-analytics --help
togai-analytics --skip-llm --approach regular --output report.json

# Python API
from togai_llm_analytics.analytics import SalesAnalyzerRegular
analyzer = SalesAnalyzerRegular()
results = analyzer.run_analysis()
```

## Documentation & Links

- [Installation Guide](docs/setup/INSTALLATION_GUIDE.md)
- [Development Documentation](docs/development/)
- [Usage Guides](docs/usage/)

## Contact

ttunca@evin-ai.com
