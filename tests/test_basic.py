"""
Test suite for Togai LLM Analytics package.

Basic tests to ensure the package imports and core functionality works.
"""

import pytest
from unittest.mock import Mock, patch
import tempfile
import os


def test_package_imports():
    """Test that all main package components can be imported"""
    try:
        from togai_llm_analytics import (
            Customer,
            Sale,
            DatabaseManager,
            SalesAnalyzerRegular,
            SalesAnalyzerDataclass,
            SalesAnalyzerPydantic,
            LLMRecommendationEngine,
            DataRepository,
            DataSeeder,
            setup_database,
        )

        assert True, "All imports successful"
    except ImportError as e:
        pytest.fail(f"Import failed: {e}")


def test_database_manager():
    """Test DatabaseManager functionality"""
    from togai_llm_analytics import DatabaseManager

    # Create temporary database
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as temp_db:
        db_url = f"sqlite:///{temp_db.name}"

    try:
        db_manager = DatabaseManager(db_url)
        db_manager.create_tables()

        # Test session creation
        session = db_manager.get_session()
        assert session is not None
        session.close()

        # Test cleanup
        db_manager.close_engine()

    finally:
        # Clean up temporary file
        if os.path.exists(temp_db.name):
            os.unlink(temp_db.name)


def test_model_creation():
    """Test that models can be created"""
    from togai_llm_analytics import Customer, Sale

    # Test Customer creation
    customer = Customer(name="Test User", email="test@example.com", tier="bronze")
    assert customer.name == "Test User"
    assert customer.email == "test@example.com"
    assert customer.tier == "bronze"

    # Test Sale creation
    sale = Sale(customer_id=1, product="Test Product", quantity=2, price=99.99)
    assert sale.product == "Test Product"
    assert sale.quantity == 2
    assert sale.price == 99.99
    assert sale.total_amount == 199.98


def test_llm_engine_initialization():
    """Test LLM engine initialization (without API key)"""
    from togai_llm_analytics import LLMRecommendationEngine

    # Test without API key
    with patch.dict(os.environ, {}, clear=True):
        engine = LLMRecommendationEngine()
        assert not engine.available
        assert engine.api_key is None


def test_analytics_classes_initialization():
    """Test that analytics classes can be initialized"""
    from togai_llm_analytics import (
        DatabaseManager,
        SalesAnalyzerRegular,
        SalesAnalyzerDataclass,
        SalesAnalyzerPydantic,
        LLMRecommendationEngine,
    )

    # Create temporary database
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as temp_db:
        db_url = f"sqlite:///{temp_db.name}"

    try:
        db_manager = DatabaseManager(db_url)
        db_manager.create_tables()

        # Create real LLM engine for Pydantic validation (without API key to avoid actual calls)
        llm_engine = LLMRecommendationEngine()

        # Mock LLM engine for non-Pydantic classes
        mock_llm = Mock()
        mock_llm.available = False

        # Test Regular class
        with patch("builtins.print"):  # Suppress print output
            analyzer_regular = SalesAnalyzerRegular(db_manager, mock_llm)
            assert analyzer_regular.db_manager == db_manager

        # Test Dataclass
        with patch("builtins.print"):  # Suppress print output
            analyzer_dataclass = SalesAnalyzerDataclass(db_manager, mock_llm)
            assert analyzer_dataclass.db_manager == db_manager

        # Test Pydantic (uses real LLM engine for validation)
        with patch("builtins.print"):  # Suppress print output
            analyzer_pydantic = SalesAnalyzerPydantic(
                db_manager=db_manager, llm_engine=llm_engine
            )
            assert analyzer_pydantic.db_manager == db_manager

    finally:
        # Clean up
        if os.path.exists(temp_db.name):
            os.unlink(temp_db.name)


if __name__ == "__main__":
    pytest.main([__file__])
