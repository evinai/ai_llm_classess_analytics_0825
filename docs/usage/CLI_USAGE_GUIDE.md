# Togai LLM Analytics CLI - Usage Guide

## Overview

The Togai LLM Analytics CLI is a comprehensive command-line tool that provides:
- **Business Analytics**: Generate insights using different Python class approaches
- **AI Recommendations**: LLM-powered business intelligence
- **Package Management**: Clean workspace and build distributions
- **Performance Testing**: Compare implementation approaches

## Installation

### Prerequisites
```bash
# Python 3.9+ required
python --version

# Install in development mode
pip install -e ".[dev]"

# Or install from distribution
pip install togai-llm-analytics
```

### Environment Setup
```bash
# Set OpenAI API key for LLM features (optional)
export OPENAI_API_KEY="your-api-key-here"

# Or create .env file
echo "OPENAI_API_KEY=your-api-key-here" > .env
```

## Quick Start

### 1. Basic Analytics
```bash
# Run analytics with default settings
togai-analytics

# Use specific approach
togai-analytics --approach pydantic --verbose

# Generate comprehensive report
togai-analytics --all-approaches --output complete_analysis.json
```

### 2. Package Management
```bash
# Clean workspace
togai-analytics --clean

# Build distribution packages
togai-analytics --build-dist

# Clean only reports
togai-analytics --clean-reports
```

## Command Reference

### Analytics Commands

#### Basic Usage
```bash
# Default analytics (pydantic approach)
togai-analytics

# Specify approach
togai-analytics --approach dataclass
togai-analytics --approach regular
togai-analytics --approach pydantic
```

#### Advanced Analytics
```bash
# Run all approaches and compare
togai-analytics --all-approaches --verbose

# Performance benchmarking
togai-analytics --performance-test

# Custom output file
togai-analytics --output reports/monthly_analysis.json

# Custom database
togai-analytics --database sqlite:///production.db
```

#### LLM Integration
```bash
# Use specific LLM model
togai-analytics --llm-model gpt-4
togai-analytics --llm-model gpt-4-turbo
togai-analytics --llm-model gpt-3.5-turbo

# Skip AI recommendations
togai-analytics --skip-llm

# Verbose AI processing
togai-analytics --llm-model gpt-4 --verbose
```

### Package Management Commands

#### Workspace Cleaning
```bash
# Clean all temporary files and build artifacts
togai-analytics --clean

# Clean with detailed output
togai-analytics --clean --verbose

# Clean only analytics reports and databases
togai-analytics --clean-reports
```

**What gets cleaned:**
- Build artifacts: `build/`, `dist/`, `*.egg-info/`
- Python cache: `__pycache__/`, `*.pyc`, `*.pyo`
- Test artifacts: `.pytest_cache/`, `.coverage`
- Development files: `.mypy_cache/`, `*.log`
- Analytics outputs: `*.json`, `*.db`

#### Distribution Building
```bash
# Build wheel and source distribution
togai-analytics --build-dist

# Build with detailed output
togai-analytics --build-dist --verbose
```

**Build process:**
1. Cleans previous builds
2. Creates wheel (.whl) and source (.tar.gz) distributions
3. Reports file sizes and locations
4. Validates package structure

### Database Management

#### Setup Sample Data
```bash
# Initialize database with sample data
togai-analytics --setup-sample-data

# Use custom database location
togai-analytics --setup-sample-data --database sqlite:///test.db
```

#### Database Operations
```bash
# Work with existing database
togai-analytics --database sqlite:///existing.db

# Create new analysis database
togai-analytics --database sqlite:///new_analysis.db --setup-sample-data
```

## Usage Examples

### Example 1: Complete Analytics Workflow
```bash
# 1. Setup fresh database
togai-analytics --setup-sample-data --database analytics.db

# 2. Run comprehensive analysis
togai-analytics --all-approaches --database analytics.db --verbose

# 3. Generate performance report
togai-analytics --performance-test --database analytics.db

# 4. Clean temporary files
togai-analytics --clean-reports
```

### Example 2: AI-Powered Analysis
```bash
# Set API key
export OPENAI_API_KEY="your-key"

# Run AI-enhanced analysis
togai-analytics --approach pydantic --llm-model gpt-4 --verbose

# Generate AI recommendations for all approaches
togai-analytics --all-approaches --llm-model gpt-4 --output ai_insights.json
```

### Example 3: Development Workflow
```bash
# Clean workspace before development
togai-analytics --clean

# Run tests and analysis
togai-analytics --performance-test --verbose

# Build and test distribution
togai-analytics --build-dist
pip install dist/*.whl

# Clean after development
togai-analytics --clean
```

### Example 4: Production Analytics
```bash
# Production analysis with custom settings
togai-analytics \
  --approach pydantic \
  --database sqlite:///production.db \
  --output reports/$(date +%Y-%m-%d)_analysis.json \
  --llm-model gpt-3.5-turbo \
  --verbose
```

## Configuration Options

### Command-Line Arguments

| Argument | Description | Default | Example |
|----------|-------------|---------|---------|
| `--approach` | Class implementation approach | `pydantic` | `--approach dataclass` |
| `--database` | Database URL | `sqlite:///analytics.db` | `--database sqlite:///prod.db` |
| `--output` | Output file path | Auto-generated | `--output report.json` |
| `--llm-model` | LLM model name | `gpt-3.5-turbo` | `--llm-model gpt-4` |
| `--verbose` | Enable detailed output | `False` | `--verbose` |
| `--all-approaches` | Run all approaches | `False` | `--all-approaches` |
| `--performance-test` | Run benchmarks | `False` | `--performance-test` |
| `--skip-llm` | Disable AI features | `False` | `--skip-llm` |
| `--clean` | Clean workspace | `False` | `--clean` |
| `--clean-reports` | Clean reports only | `False` | `--clean-reports` |
| `--build-dist` | Build packages | `False` | `--build-dist` |

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | OpenAI API key for LLM features | `sk-...` |
| `DATABASE_URL` | Default database URL | `sqlite:///data.db` |

## Output Files

### Analytics Reports
- **Format**: JSON with structured analytics data
- **Location**: Current directory or `reports/` if it exists
- **Naming**: `analytics_{approach}_cli.json`

### Distribution Files
- **Location**: `dist/` directory
- **Types**: 
  - Wheel (`.whl`) - Binary distribution
  - Source (`.tar.gz`) - Source distribution

### Example Report Structure
```json
{
  "approach": "pydantic",
  "timestamp": "2025-08-07T22:00:00",
  "analytics": {
    "total_revenue": 150000.00,
    "total_customers": 250,
    "top_products": [...],
    "revenue_trends": [...]
  },
  "ai_recommendations": {
    "insights": "Revenue shows strong growth...",
    "recommendations": [...]
  },
  "llm_model": "gpt-4"
}
```

## Troubleshooting

### Common Issues

#### 1. Missing Dependencies
```bash
# Error: ModuleNotFoundError
# Solution: Install dependencies
pip install -e ".[dev]"
```

#### 2. Database Errors
```bash
# Error: Database not found
# Solution: Initialize with sample data
togai-analytics --setup-sample-data
```

#### 3. LLM API Errors
```bash
# Error: OpenAI API key not found
# Solution: Set environment variable
export OPENAI_API_KEY="your-key"

# Or skip LLM features
togai-analytics --skip-llm
```

#### 4. Build Tool Missing
```bash
# Error: Build tool not found
# Solution: Install build tools
pip install build wheel

# Or use package installation
pip install -e ".[dev]"
```

### Debug Mode
```bash
# Enable verbose output for debugging
togai-analytics --verbose --approach pydantic

# Check package installation
pip list | grep togai

# Verify CLI availability
which togai-analytics
togai-analytics --help
```

## Performance Tips

### 1. Optimize Database Operations
```bash
# Use specific database for better performance
togai-analytics --database sqlite:///optimized.db

# Clean database regularly
togai-analytics --clean-reports
```

### 2. LLM Usage
```bash
# Use faster model for development
togai-analytics --llm-model gpt-3.5-turbo

# Skip LLM for quick testing
togai-analytics --skip-llm --performance-test
```

### 3. Workspace Management
```bash
# Regular cleaning improves performance
togai-analytics --clean

# Clean only what's needed
togai-analytics --clean-reports
```

## Integration Examples

### 1. CI/CD Pipeline
```yaml
# .github/workflows/analytics.yml
- name: Run Analytics
  run: |
    togai-analytics --all-approaches --output ci_report.json
    togai-analytics --clean
```

### 2. Cron Job
```bash
# Daily analytics report
0 9 * * * cd /path/to/project && togai-analytics --output daily_$(date +\%Y-\%m-\%d).json
```

### 3. Docker Integration
```dockerfile
RUN pip install togai-llm-analytics
CMD ["togai-analytics", "--all-approaches", "--verbose"]
```

## Support and Contributing

### Getting Help
```bash
# Show help
togai-analytics --help

# Check version
togai-analytics --version

# Enable verbose output for debugging
togai-analytics --verbose
```

### Contributing
1. Fork the repository
2. Install in development mode: `pip install -e ".[dev]"`
3. Run tests: `pytest`
4. Clean workspace: `togai-analytics --clean`
5. Build distributions: `togai-analytics --build-dist`

This CLI provides a comprehensive toolkit for analytics, AI integration, and package management. Use the examples above to get started and explore the full capabilities of the Togai LLM Analytics platform.
