# What Happens When You Don't Change Version Numbers

## 🔍 **Summary: It Depends on Where You're Publishing**

| Action             | Result                        | Issue Level  |
| ------------------ | ----------------------------- | ------------ |
| **Local Build**    | ✅ Works - Overwrites files    | 🟡 No problem |
| **Git Push**       | ✅ Works - Code changes pushed | 🟡 No problem |
| **GitHub Release** | ❌ Fails - Tag already exists  | 🔴 **ERROR**  |
| **PyPI Publish**   | ❌ Fails - Version exists      | 🔴 **ERROR**  |

## **Scenario 1: Building Locally (✅ WORKS)**

```bash
make build  # Same version, no problems
```

**What Happens:**
- ✅ Build succeeds normally
- ✅ Overwrites existing `dist/` files with same version
- ✅ New content, same version number
- 🟡 **Potential Confusion**: Same version, different content

**Example:**
```bash
# First build
dist/togai_llm_analytics-0.1.0-py3-none-any.whl  # Created 23:22

# Second build (no version change)  
dist/togai_llm_analytics-0.1.0-py3-none-any.whl  # Overwritten 23:24
```

## **Scenario 2: Git Push (✅ WORKS)**

```bash
git add .
git commit -m "Fixed some bugs"
git push origin master
```

**What Happens:**
- ✅ Code changes are pushed successfully
- ✅ GitHub shows the new commits
- ✅ CI runs and builds (with same version)
- 🟡 **No Version Tracking**: Changes exist but version doesn't reflect them

## **Scenario 3: GitHub Releases (❌ FAILS)**

```bash
git tag v0.1.0  # Same tag again
git push origin v0.1.0
```

**What Happens:**
```
! [rejected]        v0.1.0 -> v0.1.0 (already exists)
error: failed to push some refs
```

**Or via GitHub UI:**
- ❌ "Tag v0.1.0 already exists"
- ❌ Cannot create release with duplicate tag

## **Scenario 4: PyPI Publishing (❌ FAILS)**

```bash
twine upload dist/*
```

**What Happens:**
```
HTTPError: 400 Bad Request from https://upload.pypi.org/legacy/
File already exists. See https://pypi.org/help/#file-name-reuse
```

**Why This Fails:**
- PyPI prevents overwriting existing versions
- This protects users from unexpected changes
- Once published, a version is **immutable**

## **Scenario 5: TestPyPI (❌ ALSO FAILS)**

```bash
twine upload --repository testpypi dist/*
```

Same error - TestPyPI also prevents version reuse.

## **Real-World Example: What Should You Do?**

### ❌ **Bad Practice:**
```python
# __init__.py stays: __version__ = "0.1.0"
# Made bug fixes, added features, but forgot to bump version
# Try to publish → FAILS
```

### ✅ **Good Practice:**
```python
# __init__.py: __version__ = "0.1.1"  # Bump for bug fixes
# OR: __version__ = "0.2.0"          # Bump for new features
# OR: __version__ = "1.0.0"          # Bump for breaking changes
```

## **CI/CD Implications**

### **GitHub Actions Behavior:**
- ✅ **Test Job**: Runs fine (tests code, not version)
- ✅ **Build Job**: Succeeds, creates artifacts with same version
- ❌ **Release Job**: Fails if trying to create existing tag
- 🟡 **Artifacts**: Same version number, different content (confusing!)

### **Artifact Downloads:**
Users downloading "v0.1.0" might get different code depending on when they downloaded it.

## **Best Practices to Avoid Issues**

### 1. **Always Bump Version for Changes**
```python
# For any code change that gets pushed:
__version__ = "0.1.1"  # Even tiny bug fixes
```

### 2. **Use Pre-release Versions for Testing**
```python
__version__ = "0.1.1a1"  # Alpha
__version__ = "0.1.1b1"  # Beta  
__version__ = "0.1.1rc1" # Release candidate
```

### 3. **Automate Version Checking**
Add to your workflow:
```bash
# Check if version changed
git diff HEAD~1 src/togai_llm_analytics/__init__.py | grep __version__
```

### 4. **Use Semantic Versioning**
- **0.1.0 → 0.1.1**: Bug fixes
- **0.1.0 → 0.2.0**: New features
- **0.1.0 → 1.0.0**: Breaking changes

## **Recovery Strategies**

### **If You Forgot to Bump Version:**

#### **Before Pushing:**
```bash
# Easy fix - just bump version
vim src/togai_llm_analytics/__init__.py
# Change: __version__ = "0.1.1"
git add .
git commit -m "Bump version to 0.1.1"
```

#### **After Pushing (but before tagging):**
```bash
# Bump version in new commit
vim src/togai_llm_analytics/__init__.py
git add .
git commit -m "Bump version to 0.1.1"
git push
```

#### **After Failed PyPI Upload:**
```bash
# Must bump version, no way around it
vim src/togai_llm_analytics/__init__.py
# Change: __version__ = "0.1.1"
make build
twine upload dist/*  # Now works
```

## **🎯 Key Takeaway**

**Version numbers are FOREVER in public repositories (GitHub releases, PyPI).**

- ✅ **Local development**: No issues with same versions
- ❌ **Public publishing**: Requires unique versions always
- 🎯 **Best practice**: Bump version for every change you plan to publish

**Rule of thumb**: If the code changed, the version should change!
