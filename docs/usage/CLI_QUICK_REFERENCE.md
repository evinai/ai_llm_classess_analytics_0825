# Togai Analytics CLI - Quick Reference

## Essential Commands

### Analytics
```bash
# Basic usage
togai-analytics                                    # Default pydantic analytics
togai-analytics --approach dataclass              # Use dataclass approach
togai-analytics --all-approaches                  # Compare all approaches
togai-analytics --performance-test                # Benchmark performance

# With AI
togai-analytics --llm-model gpt-4 --verbose      # AI-powered insights
togai-analytics --skip-llm                        # Skip AI features
```

### Package Management
```bash
# Workspace
togai-analytics --clean                           # Clean all artifacts
togai-analytics --clean-reports                   # Clean reports only
togai-analytics --build-dist                      # Build distributions

# Database
togai-analytics --setup-sample-data               # Initialize sample data
```

### Advanced Usage
```bash
# Custom configuration
togai-analytics --database sqlite:///custom.db --output report.json --verbose

# Production workflow
togai-analytics --all-approaches --llm-model gpt-4 --output production_$(date +%Y%m%d).json
```

## File Patterns Cleaned

| Command | Files Removed |
|---------|---------------|
| `--clean` | `build/`, `dist/`, `*.egg-info/`, `__pycache__/`, `*.pyc`, `*.db`, `*.json`, `.coverage`, `.pytest_cache/` |
| `--clean-reports` | `*.json`, `*.db`, `reports/*.json`, `*.log` |

## LLM Models Available
- `gpt-4o-mini` (default) - Fast, cost-effective
- `gpt-4o` - Most powerful  
- `gpt-4-turbo` - Balanced performance
- `gpt-3.5-turbo` - Fastest, cheapest

## Output Locations
- **Reports**: Current directory or `reports/` if exists
- **Distributions**: `dist/` directory
- **Logs**: Console output (use `--verbose` for details)

## Common Workflows

### Development
```bash
togai-analytics --clean                           # Clean workspace
togai-analytics --performance-test --verbose      # Test performance
togai-analytics --build-dist                      # Build package
```

### Analysis
```bash
togai-analytics --setup-sample-data               # Prepare data
togai-analytics --all-approaches --verbose        # Full analysis
togai-analytics --clean-reports                   # Clean reports
```

### CI/CD
```bash
togai-analytics --all-approaches --skip-llm       # Automated testing
togai-analytics --build-dist                      # Package building
```

## Troubleshooting
- **Missing API key**: Use `--skip-llm` or set `OPENAI_API_KEY`
- **Database errors**: Run `--setup-sample-data`
- **Build failures**: Install with `pip install -e ".[dev]"`
- **Permission issues**: Check file permissions in project directory

## Help
```bash
togai-analytics --help                            # Full help
togai-analytics --version                         # Version info
```
