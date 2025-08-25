#!/bin/bash

# Script to organize docs folder structure
# Temporary script - will be deleted after execution

echo "🗂️  Organizing docs folder structure..."

# Navigate to docs directory
cd docs

echo "📁 Creating directory structure..."

# Create directories if they don't exist
mkdir -p setup
mkdir -p development
mkdir -p usage
mkdir -p releases
mkdir -p archive

echo "📦 Moving Setup & Installation files..."
# Setup & Installation
mv GITHUB_RELEASE_TUTORIAL.md development/ 2>/dev/null || echo "GITHUB_RELEASE_TUTORIAL.md already moved or doesn't exist"

echo "🔧 Moving Usage & CLI files..."
# Usage & CLI Documentation
mv CLI_QUICK_REFERENCE.md usage/ 2>/dev/null
mv CLI_SUMMARY.md usage/ 2>/dev/null
mv CLI_USAGE_GUIDE.md usage/ 2>/dev/null
mv HOW_LLM_RECOMMENDATIONS_WORK.md usage/ 2>/dev/null
mv MODEL_SELECTION_ENHANCEMENT.md usage/ 2>/dev/null

echo "📋 Moving Release files..."
# Releases
mv RELEASE_v0.1.0.md releases/ 2>/dev/null

echo "🗄️  Moving Archive/Legacy files..."
# Archive/Legacy files
mv CHAT_ALL.MD archive/ 2>/dev/null
mv CHAT_v2.md archive/ 2>/dev/null
mv chat.json archive/ 2>/dev/null
mv chat_v2.json archive/ 2>/dev/null
mv COMPLETION_SUMMARY.md archive/ 2>/dev/null
mv PROJECT_MODERNIZATION_LEGACY.md archive/ 2>/dev/null
mv PROJECT_STATUS.md archive/ 2>/dev/null
mv README_REVIEW_SUMMARY.md archive/ 2>/dev/null

echo "📊 Final directory structure:"
echo "docs/"
echo "├── setup/"
ls -1 setup/ | sed 's/^/│   ├── /'
echo "├── development/"
ls -1 development/ | sed 's/^/│   ├── /'
echo "├── usage/"
ls -1 usage/ | sed 's/^/│   ├── /'
echo "├── releases/"
ls -1 releases/ | sed 's/^/│   ├── /'
echo "├── archive/"
ls -1 archive/ | sed 's/^/│   ├── /'
echo "└── [remaining files]"
ls -1 . -I setup -I development -I usage -I releases -I archive -I templates | sed 's/^/    ├── /'

echo "✅ Documentation organization complete!"
echo "🗑️  This script will be deleted after execution."
