"""
Togai LLM Analytics Package

A modern analytics package demonstrating SQLAlchemy ORM, different Python class approaches,
and LLM integration for intelligent business insights.

This package showcases three different Python class implementation patterns:
- Regular classes with computed properties
- Dataclasses with field validation
- Pydantic models with automatic validation

All approaches integrate with SQLAlchemy ORM for database operations and OpenAI LLM
for generating intelligent business recommendations.
"""

__version__ = "0.1.0"
__author__ = "Analytics Team"
__email__ = "analytics@togai.com"

# Main package exports
from .models import Customer, Sale, DatabaseManager
from .analytics import (
    SalesAnalyzerRegular,
    SalesAnalyzerDataclass,
    SalesAnalyzerPydantic,
)
from .llm import LLMRecommendationEngine
from .database import DataRepository, DataSeeder, setup_database

__all__ = [
    # Models
    "Customer",
    "Sale",
    "DatabaseManager",
    # Analytics
    "SalesAnalyzerRegular",
    "SalesAnalyzerDataclass",
    "SalesAnalyzerPydantic",
    # LLM
    "LLMRecommendationEngine",
    # Database
    "DataRepository",
    "DataSeeder",
    "setup_database",
]

# Package metadata
__title__ = "togai-llm-analytics"
__description__ = "Modern analytics package with SQLAlchemy ORM and LLM integration"
__url__ = "https://github.com/togai/togai-llm-analytics"
__version_info__ = tuple(int(i) for i in __version__.split("."))
