# 📦 Togai LLM Analytics - Installation Guide

## 🎯 Quick Start

Choose your installation method based on your needs:

- **[PyPI Installation](#-pypi-installation-recommended)** - For general use
- **[GitHub Releases](#-github-releases)** - For specific versions or development
- **[Source Installation](#-source-installation)** - For contributors or latest features

---

## 🔧 Requirements

- **Python**: 3.9, 3.10, 3.11, or 3.12
- **Operating System**: Windows, macOS, or Linux
- **Optional**: OpenAI API key for LLM features

### Check Your Python Version

```bash
python --version
# or
python3 --version
```

---

## 🚀 PyPI Installation (Recommended)

### Basic Installation

```bash
pip install togai-llm-analytics
```

### With Optional LLM Dependencies

```bash
pip install togai-llm-analytics[llm]
```

### Verify Installation

```bash
# Test the package
python -c "import togai_llm_analytics; print(f'Version: {togai_llm_analytics.__version__}')"

# Test the CLI
togai-analytics --help
```

---

## 📋 GitHub Releases

### Step 1: Find the Right Release

1. Go to [Releases Page](https://github.com/evinai/ai_llm_classess_analytics_0825/releases)
2. Choose the version you need:
   - **Latest Release**: Most stable, recommended for production
   - **Pre-releases**: Tagged with `alpha`, `beta`, or `rc` - for testing

### Step 2: Download Options

#### Option A: Install from Release (Recommended)

```bash
# Replace v0.1.0 with the version you want
pip install https://github.com/evinai/ai_llm_classess_analytics_0825/releases/download/v0.1.0/togai_llm_analytics-0.1.0-py3-none-any.whl
```

#### Option B: Download and Install Manually

1. **Download the wheel file** (`.whl`):
   - Click on `togai_llm_analytics-X.X.X-py3-none-any.whl`
   - Save to your computer

2. **Install the downloaded file**:
   ```bash
   pip install /path/to/togai_llm_analytics-X.X.X-py3-none-any.whl
   ```

#### Option C: Download Source Code

1. **Download source**:
   - Click "Source code (zip)" or "Source code (tar.gz)"
   - Extract the archive

2. **Install from source**:
   ```bash
   cd togai-llm-analytics-X.X.X
   pip install .
   ```

---

## 🛠️ Source Installation

### For Contributors or Latest Features

```bash
# Clone the repository
git clone https://github.com/evinai/ai_llm_classess_analytics_0825.git
cd ai_llm_classess_analytics_0825

# Install in development mode
pip install -e ".[dev]"

# Or use the provided Makefile
make install-dev
```

---

## 🎮 Usage Examples

### Command Line Interface

```bash
# Basic usage (no LLM)
togai-analytics --skip-llm --approach regular --output my_report.json

# View help
togai-analytics --help

# With LLM (requires API key)
export OPENAI_API_KEY="your-api-key-here"
togai-analytics --approach pydantic --output enhanced_report.json
```

### Python API

```python
import togai_llm_analytics
from togai_llm_analytics.analytics import RegularAnalyzer

# Create analyzer
analyzer = RegularAnalyzer()

# Run analysis (example)
results = analyzer.analyze(your_data)
print(f"Analysis complete: {results}")
```

---

## 🔑 LLM Integration Setup

### 1. Get OpenAI API Key

1. Sign up at [OpenAI Platform](https://platform.openai.com/)
2. Go to API Keys section
3. Create a new secret key

### 2. Configure API Key

#### Option A: Environment Variable (Recommended)

```bash
# Linux/macOS
export OPENAI_API_KEY="sk-your-key-here"

# Windows (Command Prompt)
set OPENAI_API_KEY=sk-your-key-here

# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-key-here"
```

#### Option B: .env File

Create a `.env` file in your project directory:

```bash
OPENAI_API_KEY=sk-your-key-here
```

### 3. Install LLM Dependencies

```bash
pip install togai-llm-analytics[llm]
# or if already installed:
pip install openai python-dotenv
```

---

## 🚨 Troubleshooting

### Common Issues

#### ❌ "Command not found: togai-analytics"

**Solution**: Ensure the package is installed in the active Python environment:

```bash
pip show togai-llm-analytics
# If not found, reinstall:
pip install togai-llm-analytics
```

#### ❌ "ModuleNotFoundError: No module named 'togai_llm_analytics'"

**Solutions**:
1. Check Python environment:
   ```bash
   which python
   pip list | grep togai
   ```

2. Reinstall in current environment:
   ```bash
   pip install --force-reinstall togai-llm-analytics
   ```

#### ❌ "Permission denied" during installation

**Solutions**:
```bash
# Use user installation
pip install --user togai-llm-analytics

# Or use virtual environment (recommended)
python -m venv myenv
source myenv/bin/activate  # Linux/macOS
# myenv\Scripts\activate  # Windows
pip install togai-llm-analytics
```

#### ❌ Python version compatibility

```bash
# Check your Python version
python --version

# Upgrade Python if needed (using pyenv example)
pyenv install 3.11.0
pyenv global 3.11.0
```

### Getting Help

1. **Check the logs**: Run with verbose mode
   ```bash
   togai-analytics --help  # Shows all options
   ```

2. **GitHub Issues**: [Report a bug](https://github.com/evinai/ai_llm_classess_analytics_0825/issues)

3. **Documentation**: Check the `docs/` folder in the repository

---

## 🔄 Updating

### Update from PyPI

```bash
pip install --upgrade togai-llm-analytics
```

### Check Current Version

```bash
python -c "import togai_llm_analytics; print(togai_llm_analytics.__version__)"
```

### Update from GitHub

```bash
pip install --upgrade https://github.com/evinai/ai_llm_classess_analytics_0825/releases/download/vX.X.X/togai_llm_analytics-X.X.X-py3-none-any.whl
```

---

## 📊 Version Compatibility

| Version | Python Support | Features                             |
| ------- | -------------- | ------------------------------------ |
| 0.1.x   | 3.9 - 3.12     | Core analytics, CLI, LLM integration |
| Future  | 3.9 - 3.13     | Enhanced features                    |

---

## 🎯 Next Steps

After installation:

1. **Try the examples**:
   ```bash
   # Download examples (if installed from source)
   python examples/basic_usage.py
   ```

2. **Read the documentation**: Check `README.md` and `docs/` folder

3. **Join the community**: Star the repository and contribute!

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] Package installed successfully
- [ ] CLI command works: `togai-analytics --help`
- [ ] Python import works: `import togai_llm_analytics`
- [ ] (Optional) OpenAI API key configured
- [ ] (Optional) LLM dependencies installed

**🎉 You're ready to use Togai LLM Analytics!**
