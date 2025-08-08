"""
Analytics module for different Python class implementation patterns.

This module demonstrates three different approaches to building analytics classes:
- Regular classes with computed properties
- Dataclasses with field validation
- Pydantic models with automatic validation

All approaches use the same underlying data repository and LLM integration.
"""

from .regular import SalesAnalyzerRegular
from .dataclass_impl import SalesAnalyzerDataclass
from .pydantic_impl import SalesAnalyzerPydantic

__all__ = ["SalesAnalyzerRegular", "SalesAnalyzerDataclass", "SalesAnalyzerPydantic"]
