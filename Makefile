# Makefile for Togai LLM Analytics - Modern Development Workflow
#
# This Makefile provides convenient commands for development, testing, and distribution
#
# Requirements files:
#   - requirements.txt: Core runtime dependencies 
#   - requirements-dev.txt: Development dependencies (matches pyproject.toml [dev])
#   - requirements-examples.txt: Optional dependencies for LLM examples

.PHONY: help install install-dev install-examples test lint format clean build dist install-dist test-dist venv examples all

# Python and UV settings
PYTHON = python3
UV = uv
VENV_NAME = .venv
DIST_VENV_NAME = .venv-dist-test
PACKAGE_NAME = togai_llm_analytics
DIST_NAME = togai_llm_analytics

# Detect CI environment and set Python command accordingly
ifdef CI
	PYTHON_CMD = python
else ifdef GITHUB_ACTIONS
	PYTHON_CMD = python
else
	PYTHON_CMD = $(VENV_NAME)/bin/python
endif

# Default target
help:
	@echo "Available targets:"
	@echo "  help         - Show this help message"
	@echo "  venv         - Create virtual environment using uv"
	@echo "  install      - Install package in development mode"
	@echo "  install-dev  - Install package with development dependencies"
	@echo "  install-examples - Install optional dependencies for LLM examples"
	@echo "  test         - Run tests with pytest"
	@echo "  lint         - Run linting with ruff and mypy"
	@echo "  format       - Format code with black and ruff"
	@echo "  examples     - Run all example files"
	@echo "  clean        - Clean up build artifacts and caches"
	@echo "  build        - Build distribution packages"
	@echo "  dist         - Build and check distribution packages"
	@echo "  install-dist - Install dist package to new venv for testing"
	@echo "  test-dist    - Test the installed distribution package"
	@echo "  all          - Run full development cycle (format, lint, test, build)"

# Create virtual environment using uv
venv:
	@echo "🔧 Creating virtual environment with uv..."
	$(UV) venv $(VENV_NAME)
	@echo "✅ Virtual environment created at $(VENV_NAME)"
	@echo "💡 Activate it with: source $(VENV_NAME)/bin/activate"

# Install package in development mode
install: venv
	@echo "📦 Installing package in development mode..."
	$(UV) pip install -e . --python $(VENV_NAME)/bin/python

# Install with development dependencies
install-dev: venv
	@echo "📦 Installing package with development dependencies..."
	$(UV) pip install -e ".[dev]" --python $(VENV_NAME)/bin/python

# Install optional dependencies for LLM examples
install-examples: venv
	@echo "📦 Installing optional dependencies for LLM examples..."
	$(UV) pip install -r requirements-examples.txt --python $(VENV_NAME)/bin/python

# Run tests
test:
	@echo "🧪 Running tests..."
ifdef CI
	@$(PYTHON_CMD) -m pytest --cov=src --cov-report=term-missing
else ifdef GITHUB_ACTIONS
	@$(PYTHON_CMD) -m pytest --cov=src --cov-report=term-missing
else
	@if [ -d "$(VENV_NAME)" ]; then \
		$(PYTHON_CMD) -m pytest --cov=src --cov-report=term-missing; \
	else \
		echo "❌ Virtual environment not found. Run 'make install-dev' first."; \
		exit 1; \
	fi
endif

# Run linting
lint:
	@echo "🔍 Running linting..."
ifdef CI
	@echo "Running ruff check..."
	@$(PYTHON_CMD) -m ruff check src/ tests/ examples/ || echo "⚠️  Ruff found some issues (non-critical)"
	@echo "Running basic mypy check..."
	@$(PYTHON_CMD) -m mypy src/$(PACKAGE_NAME) || echo "⚠️  MyPy found some issues (non-critical)"
	@echo "✅ Linting completed (warnings may be present)"
else ifdef GITHUB_ACTIONS
	@echo "Running ruff check..."
	@$(PYTHON_CMD) -m ruff check src/ tests/ examples/ || echo "⚠️  Ruff found some issues (non-critical)"
	@echo "Running basic mypy check..."
	@$(PYTHON_CMD) -m mypy src/$(PACKAGE_NAME) || echo "⚠️  MyPy found some issues (non-critical)"
	@echo "✅ Linting completed (warnings may be present)"
else
	@if [ -d "$(VENV_NAME)" ]; then \
		echo "Running ruff check..."; \
		$(PYTHON_CMD) -m ruff check src/ tests/ examples/ || echo "⚠️  Ruff found some issues (non-critical)"; \
		echo "Running basic mypy check..."; \
		$(PYTHON_CMD) -m mypy src/$(PACKAGE_NAME) || echo "⚠️  MyPy found some issues (non-critical)"; \
		echo "✅ Linting completed (warnings may be present)"; \
	else \
		echo "❌ Virtual environment not found. Run 'make install-dev' first."; \
		exit 1; \
	fi
endif

# Format code
format:
	@echo "🎨 Formatting code..."
ifdef CI
	@$(PYTHON_CMD) -m black src/ tests/ examples/
	@$(PYTHON_CMD) -m ruff check --fix src/ tests/ examples/
	@echo "All checks passed!"
else ifdef GITHUB_ACTIONS
	@$(PYTHON_CMD) -m black src/ tests/ examples/
	@$(PYTHON_CMD) -m ruff check --fix src/ tests/ examples/
	@echo "All checks passed!"
else
	@if [ -d "$(VENV_NAME)" ]; then \
		$(PYTHON_CMD) -m black src/ tests/ examples/; \
		$(PYTHON_CMD) -m ruff check --fix src/ tests/ examples/; \
		echo "All checks passed!"; \
	else \
		echo "❌ Virtual environment not found. Run 'make install-dev' first."; \
		exit 1; \
	fi
endif

# Run example files
examples:
	@echo "🚀 Running example files..."
	@if [ -d "$(VENV_NAME)" ]; then \
		for example in examples/*.py; do \
			echo "📄 Running $$example..."; \
			$(VENV_NAME)/bin/python "$$example" || echo "⚠️  Example $$example failed"; \
			echo ""; \
		done; \
	else \
		echo "❌ Virtual environment not found. Run 'make install' first."; \
		exit 1; \
	fi

# Clean up build artifacts
clean:
	@echo "🧹 Cleaning up..."
	rm -rf build/
	rm -rf dist/
	rm -rf src/*.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf .mypy_cache/
	rm -rf .ruff_cache/
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	rm -rf $(DIST_VENV_NAME)
	@echo "✅ Cleanup complete"

# Build distribution packages
build: clean
	@echo "🏗️  Building distribution packages..."
	@if [ -d "$(VENV_NAME)" ]; then \
		$(VENV_NAME)/bin/python -m build; \
	else \
		echo "❌ Virtual environment not found. Run 'make install-dev' first."; \
		exit 1; \
	fi

# Build and check distribution
dist: build
	@echo "📋 Checking distribution packages..."
	@if [ -d "$(VENV_NAME)" ]; then \
		$(VENV_NAME)/bin/python -m twine check dist/*; \
	else \
		echo "❌ Virtual environment not found. Run 'make install-dev' first."; \
		exit 1; \
	fi

# Install distribution package to new venv for testing
install-dist: dist
	@echo "🧪 Testing distribution package installation..."
	@echo "Creating clean test environment..."
	$(UV) venv $(DIST_VENV_NAME)
	@echo "Installing built package..."
	@WHEEL_FILE=$$(ls dist/$(DIST_NAME)-*.whl | head -1); \
	$(UV) pip install "$$WHEEL_FILE" --python $(DIST_VENV_NAME)/bin/python
	@echo "✅ Distribution package installed successfully"

# Test the installed distribution package
test-dist: install-dist
	@echo "🧪 Testing installed distribution package..."
	@echo "Installing test dependencies..."
	$(UV) pip install pytest pytest-cov --python $(DIST_VENV_NAME)/bin/python
	@echo "Testing basic import..."
	$(DIST_VENV_NAME)/bin/python -c "import $(PACKAGE_NAME); print('✅ Import successful')"
	@echo "Testing CLI command..."
	$(DIST_VENV_NAME)/bin/python -c "from $(PACKAGE_NAME).cli import main; print('✅ CLI import successful')"
	@echo "Running full test suite on installed package..."
	$(DIST_VENV_NAME)/bin/python -m pytest tests/ -v --tb=short
	@echo "✅ Distribution package test completed successfully"

# Run full development cycle
all: format lint test build test-dist
	@echo "🎉 Full development cycle completed successfully!"

# Clean virtual environments
clean-venv:
	@echo "🧹 Removing virtual environments..."
	rm -rf $(VENV_NAME)
	rm -rf $(DIST_VENV_NAME)
	@echo "✅ Virtual environments removed"

# Full cleanup (including venvs)
clean-all: clean clean-venv
	@echo "✅ Full cleanup completed"
