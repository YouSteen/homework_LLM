# 🔧 Troubleshooting Guide

## Common Issues and Solutions

### 1. Setuptools Build Error (Python 3.13)

**Error:** `Cannot import 'setuptools.build_meta'`

**Solutions:**

#### Option A: Use the Setup Script (Recommended)

```bash
python setup.py
```

#### Option B: Manual Fix

```bash
# Upgrade pip and setuptools
pip install --upgrade pip setuptools wheel

# Install packages individually
pip install openai
pip install chromadb
pip install streamlit
pip install python-dotenv
pip install numpy
pip install pandas
```

#### Option C: Use Simplified Versions

Use the simplified versions that don't require langchain:

- `cli_interface_simple.py` instead of `cli_interface.py`
- `streamlit_app_simple.py` instead of `streamlit_app.py`
- `chatbot_simple.py` instead of `chatbot.py`

### 2. OpenAI API Key Issues

**Error:** `OpenAI API key not found`

**Solutions:**

1. Create a `.env` file in the project root
2. Add your API key: `OPENAI_API_KEY=your_actual_api_key_here`
3. Get your API key from: https://platform.openai.com/api-keys

### 3. ChromaDB Issues

**Error:** `ChromaDB connection failed`

**Solutions:**

1. Delete the `chroma_db` folder (if it exists)
2. Re-run the application to reinitialize
3. Ensure you have write permissions in the project directory

### 4. Import Errors

**Error:** `ModuleNotFoundError`

**Solutions:**

1. Install dependencies: `pip install -r requirements_simple.txt`
2. Try individual installation:
   ```bash
   pip install openai chromadb streamlit python-dotenv numpy pandas
   ```
3. Check Python version: `python --version` (should be 3.8+)

### 5. Streamlit Issues

**Error:** `streamlit command not found`

**Solutions:**

1. Install streamlit: `pip install streamlit`
2. Run with: `python -m streamlit run streamlit_app_simple.py`

## Quick Test Commands

Test if everything is working:

```bash
# Test basic imports
python -c "import openai, chromadb, streamlit, dotenv; print('✅ All imports successful')"

# Test the system
python test_system.py

# Test CLI (simplified)
python cli_interface_simple.py

# Test web interface (simplified)
streamlit run streamlit_app_simple.py
```

## File Structure

```
chatbot/
├── setup.py                    # Automatic setup script
├── requirements_simple.txt     # Minimal dependencies
├── requirements.txt            # Full dependencies
├── cli_interface_simple.py    # Simplified CLI
├── streamlit_app_simple.py    # Simplified web interface
├── chatbot_simple.py          # Simplified chatbot
└── ... (other files)
```

## Getting Help

If you're still having issues:

1. **Check Python version:** `python --version`
2. **Check pip version:** `pip --version`
3. **Try the setup script:** `python setup.py`
4. **Use simplified versions** (files ending with '\_simple')
5. **Check console output** for specific error messages

## Alternative Installation Methods

### Using Conda (if available)

```bash
conda create -n smart-librarian python=3.11
conda activate smart-librarian
pip install -r requirements_simple.txt
```

### Using Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements_simple.txt
```

---

**Need more help?** Check the main README.md for detailed documentation.
