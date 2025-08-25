# Version Management Guide

## Current Setup: Single Source of Truth

✅ **Implemented Dynamic Versioning**
- Version is defined ONLY in `src/togai_llm_analytics/__init__.py`
- `pyproject.toml` uses `dynamic = ["version"]` to read from `__init__.py`
- No more duplicate version definitions!

## Version Definition Location

**File**: `src/togai_llm_analytics/__init__.py`

```python
__version__ = "0.1.0"
```

**Configuration**: `pyproject.toml`

```toml
[project]
dynamic = ["version"]

[tool.hatch.version]
path = "src/togai_llm_analytics/__init__.py"
```

## How to Update Version

### 1. **For Development/Testing**
Edit `src/togai_llm_analytics/__init__.py`:

```python
__version__ = "0.1.1"  # or whatever version you need
```

### 2. **For Releases**
Follow semantic versioning (SemVer):

- **Patch** (0.1.0 → 0.1.1): Bug fixes
- **Minor** (0.1.0 → 0.2.0): New features, backward compatible
- **Major** (0.1.0 → 1.0.0): Breaking changes

## GitHub Release Workflow

### Option 1: Manual Version Management

```bash
# 1. Update version in __init__.py
vim src/togai_llm_analytics/__init__.py
# Change: __version__ = "0.2.0"

# 2. Test the build
make all

# 3. Commit and tag
git add .
git commit -m "Bump version to 0.2.0"
git tag v0.2.0
git push origin master
git push origin v0.2.0

# 4. Create GitHub Release
# Go to GitHub → Releases → Create new release
# Use tag v0.2.0, add release notes
```

### Option 2: Automated with GitHub Actions (Recommended)

Create `.github/workflows/release.yml`:

```yaml
name: Release

on:
  push:
    tags:
      - 'v*'

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          
      - name: Install dependencies
        run: |
          pip install -e ".[dev]"
          
      - name: Build packages
        run: make build
        
      - name: Create GitHub Release
        uses: softprops/action-gh-release@v1
        with:
          files: dist/*
          generate_release_notes: true
```

### Option 3: Bump2version Tool (Advanced)

Install bump2version:

```bash
pip install bump2version
```

Create `.bumpversion.cfg`:

```ini
[bumpversion]
current_version = 0.1.0
commit = True
tag = True

[bumpversion:file:src/togai_llm_analytics/__init__.py]
```

Usage:

```bash
bump2version patch  # 0.1.0 → 0.1.1
bump2version minor  # 0.1.0 → 0.2.0  
bump2version major  # 0.1.0 → 1.0.0
```

## PyPI Publishing

### Manual Publishing

```bash
# 1. Build and test
make all

# 2. Upload to PyPI
pip install twine
twine upload dist/*
```

### Automated PyPI Publishing

Add to `.github/workflows/release.yml`:

```yaml
      - name: Publish to PyPI
        env:
          TWINE_USERNAME: __token__
          TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
        run: |
          pip install twine
          twine upload dist/*
```

## Version Checking Commands

```bash
# Check current version in code
python -c "import togai_llm_analytics; print(togai_llm_analytics.__version__)"

# Check version in built package
pip show togai-llm-analytics

# Check version in pyproject.toml (dynamic)
python -c "import tomllib; print(tomllib.load(open('pyproject.toml', 'rb'))['project'])"
```

## Best Practices

1. **Always test before releasing**: `make all`
2. **Use semantic versioning**: Major.Minor.Patch
3. **Tag releases**: `git tag v0.1.0`
4. **Write release notes**: Document changes
5. **Test PyPI uploads**: Use TestPyPI first for major releases

## Current Version Status

- **Current Version**: `0.1.0`
- **Version Source**: `src/togai_llm_analytics/__init__.py`
- **Build System**: Hatchling with dynamic versioning
- **Ready for**: GitHub releases, PyPI publishing

**Next Steps**: Choose your preferred release workflow (manual, bump2version, or automated) and start versioning!
