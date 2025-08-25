# OpenAI API Setup Guide

This guide explains how to set up OpenAI API integration for the Togai LLM Analytics package.

## 🔑 Getting Your OpenAI API Key

### Step 1: Create OpenAI Account
1. Visit [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Add billing information (required for API access)

### Step 2: Generate API Key
1. Go to [API Keys page](https://platform.openai.com/api-keys)
2. Click "Create new secret key"
3. Give it a descriptive name (e.g., "Togai Analytics")
4. Copy the generated key (starts with `sk-`)

⚠️ **Important**: Save your API key securely - you won't be able to see it again!

## 🛠️ Configuration Methods

### Method 1: Environment File (.env) - Recommended
```bash
# 1. Copy the template
cp .env.template .env

# 2. Edit the .env file
nano .env  # or your preferred editor

# 3. Replace 'your_openai_api_key_here' with your actual key
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### Method 2: Export Environment Variable
```bash
# Temporary (current session only)
export OPENAI_API_KEY="sk-your-actual-api-key-here"

# Permanent (add to ~/.bashrc or ~/.zshrc)
echo 'export OPENAI_API_KEY="sk-your-actual-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

### Method 3: Direct CLI Usage
```bash
# Set for single command
OPENAI_API_KEY="sk-your-key" togai-analytics --approach pydantic

# Or use environment prefix
env OPENAI_API_KEY="sk-your-key" togai-analytics --approach pydantic
```

## ✅ Testing Your Setup

### Test 1: Check API Key Recognition
```bash
# Should show that API key is found
source venv/bin/activate
togai-analytics --help

# Look for: ✅ OpenAI API key found
```

### Test 2: Run Analytics with LLM
```bash
# Run with AI recommendations
togai-analytics --approach pydantic --output test_llm.json

# Should show LLM engine available and generate recommendations
```

### Test 3: Test Different Models
```bash
# Test with different OpenAI models
togai-analytics --llm-model gpt-4o-mini --approach pydantic
togai-analytics --llm-model gpt-4o --approach pydantic
```

## 🎯 Model Selection Guide

| Model | Speed | Cost | Quality | Best For |
|-------|-------|------|---------|----------|
| `gpt-4o-mini` | ⚡ Fast | 💰 Low | ⭐⭐⭐ Good | Production apps, high-volume |
| `gpt-4o` | 🐌 Slower | 💸 High | ⭐⭐⭐⭐⭐ Excellent | Complex analysis, detailed insights |
| `gpt-3.5-turbo` | ⚡ Fast | 💰 Low | ⭐⭐ Fair | Basic recommendations |

## 🚨 Troubleshooting

### Error: "No OpenAI API key found"
```bash
# Check if key is set
echo $OPENAI_API_KEY

# If empty, set it:
export OPENAI_API_KEY="sk-your-key"
```

### Error: "Invalid API key"
- Verify your key starts with `sk-`
- Check for extra spaces or quotes
- Ensure billing is set up on OpenAI account

### Error: "Rate limit exceeded"
- You've hit API usage limits
- Wait a few minutes or upgrade your plan
- Use `--skip-llm` flag to run without AI

### Error: "Model not found"
```bash
# Use a supported model
togai-analytics --llm-model gpt-4o-mini  # Recommended
```

## 💡 Tips & Best Practices

### Security
- Never commit `.env` files to git (already in `.gitignore`)
- Use different API keys for development/production
- Rotate API keys regularly

### Cost Management
- Start with `gpt-4o-mini` (cheapest, fastest)
- Use `--skip-llm` for development/testing
- Monitor usage at [OpenAI Usage Dashboard](https://platform.openai.com/usage)

### Performance
- `gpt-4o-mini` for most use cases
- `gpt-4o` only when you need highest quality insights
- Cache results when possible

## 🔄 Running Without API Key

The CLI works perfectly without an OpenAI API key:

```bash
# Skip LLM features entirely
togai-analytics --skip-llm --approach pydantic

# Will generate all analytics except AI recommendations
```

## 📞 Support

- **OpenAI Issues**: [OpenAI Help Center](https://help.openai.com/)
- **Package Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Documentation**: [CLI Usage Guide](CLI_USAGE_GUIDE.md)
