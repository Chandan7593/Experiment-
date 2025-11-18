# Setup Guide

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Anthropic API key

## Step-by-Step Setup

### 1. Get Your Anthropic API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in to your account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (you won't be able to see it again!)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `anthropic` - Anthropic's Python SDK for Claude AI
- `python-dotenv` - Environment variable management
- `requests` - HTTP library

### 3. Configure Environment Variables

#### Option A: Using .env file (Recommended)

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit the `.env` file and add your API key:
```bash
ANTHROPIC_API_KEY=sk-ant-api03-...
```

#### Option B: Export as environment variable

```bash
export ANTHROPIC_API_KEY=sk-ant-api03-...
```

Add this to your `~/.bashrc` or `~/.zshrc` to make it permanent.

### 4. Verify Installation

Run the help command to verify everything is set up correctly:

```bash
python main.py --help
```

You should see the CLI help documentation.

### 5. Run Your First Command

Try generating themes for an industry:

```bash
python main.py themes --industry "Technology startups"
```

Or generate quick content:

```bash
python main.py quick --topic "The importance of user feedback" --platform twitter
```

## Common Issues

### ModuleNotFoundError

**Issue**: `ModuleNotFoundError: No module named 'anthropic'`

**Solution**: Install dependencies with `pip install -r requirements.txt`

### API Key Not Found

**Issue**: `Error: ANTHROPIC_API_KEY not found in environment`

**Solution**: Make sure you've created a `.env` file with your API key or exported it as an environment variable.

### Permission Errors

**Issue**: Permission denied when installing packages

**Solution**:
- Use a virtual environment (recommended):
  ```bash
  python -m venv venv
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  pip install -r requirements.txt
  ```
- Or use `pip install --user -r requirements.txt`

## Using a Virtual Environment (Recommended)

Virtual environments keep your project dependencies isolated.

### Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Deactivate When Done

```bash
deactivate
```

## Next Steps

1. Read the [README.md](README.md) for full usage documentation
2. Check out [examples/example_usage.py](examples/example_usage.py) for code examples
3. Start generating content!

## Getting Help

If you encounter any issues:
1. Check this setup guide
2. Review the README.md
3. Open an issue on GitHub with:
   - Your Python version (`python --version`)
   - The error message
   - Steps to reproduce the issue
