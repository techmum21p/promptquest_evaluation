# PromptQuest Evaluation System - Installation Guide

## Quick Install (3 Steps)

### Step 1: Ensure Python 3.8+ is installed
```bash
python3 --version
# Should show Python 3.8 or higher
```

### Step 2: Install dependencies
```bash
# Standard installation
pip install -r requirements.txt

# OR if on system Python (GCP Cloud Shell, etc.)
pip install -r requirements.txt --break-system-packages
```

### Step 3: Test installation
```bash
python3 batch_evaluation.py --help
# Should show usage instructions
```

**Done!** You're ready to run evaluations.

---

## Detailed Installation Instructions

### Prerequisites

**Required:**
- Python 3.8 or higher
- pip (Python package manager)
- 500 MB free disk space (for packages)
- 1+ GB free disk space (for visualizations if using many users)

**Operating Systems:**
- ✅ Linux (Ubuntu, Debian, CentOS, etc.)
- ✅ macOS
- ✅ Windows (with Python installed)
- ✅ Google Cloud Shell
- ✅ Docker containers

---

## Installation Methods

### Method 1: Using requirements.txt (Recommended)

```bash
# Navigate to the project directory
cd /path/to/promptquest_evaluation

# Install all dependencies
pip install -r requirements.txt
```

**If you get permission errors:**
```bash
# Option A: Use --user flag
pip install -r requirements.txt --user

# Option B: Use --break-system-packages (GCP Cloud Shell)
pip install -r requirements.txt --break-system-packages

# Option C: Use virtual environment (see Method 2)
```

---

### Method 2: Using Virtual Environment (Best Practice)

```bash
# Create virtual environment
python3 -m venv promptquest_env

# Activate virtual environment
source promptquest_env/bin/activate  # Linux/Mac
# OR
promptquest_env\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Now run the application
python batch_evaluation.py --input data.csv

# When done, deactivate
deactivate
```

**Benefits:**
- ✅ No permission issues
- ✅ Isolated from system Python
- ✅ Clean uninstall (just delete folder)
- ✅ Multiple Python versions possible

---

### Method 3: Manual Installation (If requirements.txt not available)

```bash
# Core dependencies
pip install pandas>=2.0.0
pip install numpy>=1.24.0
pip install scipy>=1.10.0

# Excel support
pip install openpyxl>=3.1.0

# Visualization
pip install matplotlib>=3.7.0
pip install seaborn>=0.12.0

# Date/time (usually included with pandas)
pip install python-dateutil>=2.8.0
```

---

### Method 4: Docker Installation (Advanced)

```dockerfile
# Create Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY *.py .

ENTRYPOINT ["python", "batch_evaluation.py"]
```

```bash
# Build image
docker build -t promptquest-eval .

# Run evaluation
docker run -v $(pwd)/data:/data promptquest-eval \
  --input /data/attempts.csv \
  --output-dir /data/outputs
```

---

---

## LangGraph Agent Installation (Optional)

The LangGraph agents require **Ollama** for local LLM inference. This is optional - the batch evaluation system works without it.

### Step 1: Install Ollama

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
- Download from https://ollama.ai/download

### Step 2: Pull a Model

```bash
# Recommended: llama3.1 (best quality)
ollama pull llama3.1

# Alternative: llama3.2:3b (faster, smaller)
ollama pull llama3.2:3b

# Alternative: mistral (good balance)
ollama pull mistral
```

### Step 3: Start Ollama Server

```bash
# Start in background
ollama serve

# Or run model directly (auto-starts server)
ollama run llama3.1
```

### Step 4: Verify Installation

```bash
# Check Ollama is running
curl http://localhost:11434/api/tags

# Test from Python
python -c "from langchain_ollama import ChatOllama; print('Ollama ready!')"
```

### Step 5: Run Agents

```bash
# Run example
python langgraph/example_usage.py
```

### Model Recommendations

| Use Case | Model | Command |
|----------|-------|---------|
| Best quality | llama3.1 | `ollama pull llama3.1` |
| Fast analysis | llama3.2:3b | `ollama pull llama3.2:3b` |
| Low memory | phi3 | `ollama pull phi3` |
| Code-focused | codellama | `ollama pull codellama` |

### Troubleshooting Ollama

**"Connection refused" error:**
```bash
# Make sure Ollama is running
ollama serve
```

**"Model not found" error:**
```bash
# Pull the model first
ollama pull llama3.1
```

**Slow performance:**
- Use a smaller model: `llama3.2:3b` or `phi3`
- Ensure adequate RAM (8GB+ recommended)
- Close other applications

**GPU acceleration (optional):**
- Ollama automatically uses GPU if available
- For NVIDIA: Install CUDA drivers
- For Apple Silicon: Works automatically

---

## Dependency Details

### Core Dependencies (Required)

| Package | Version | Purpose | Size |
|---------|---------|---------|------|
| **pandas** | ≥2.0.0 | Data manipulation, CSV/Excel reading | ~40 MB |
| **numpy** | ≥1.24.0 | Numerical computations | ~25 MB |
| **scipy** | ≥1.10.0 | Statistical functions (z-scores, etc.) | ~35 MB |
| **openpyxl** | ≥3.1.0 | Excel file (.xlsx) reading/writing | ~5 MB |
| **matplotlib** | ≥3.7.0 | Chart generation | ~40 MB |
| **seaborn** | ≥0.12.0 | Statistical visualization | ~5 MB |
| **python-dateutil** | ≥2.8.0 | Date/time parsing | ~1 MB |

**Total:** ~150 MB

### LangGraph Agent Dependencies (Optional)

| Package | Version | Purpose | Size |
|---------|---------|---------|------|
| **langgraph** | ≥0.2.0 | State machine framework for agents | ~5 MB |
| **langchain** | ≥0.3.0 | Tool integration and chains | ~20 MB |
| **langchain-core** | ≥0.3.0 | Core utilities | ~10 MB |
| **langchain-ollama** | ≥0.2.0 | Ollama LLM integration | ~2 MB |
| **langchain-anthropic** | ≥0.3.0 | Claude API integration (optional) | ~2 MB |

**Note:** Agents also require **Ollama** installed separately (see above).

### Optional Dependencies

| Package | Purpose | Install Command |
|---------|---------|-----------------|
| **Pillow** | Image manipulation, PNG to PDF conversion | `pip install Pillow>=10.0.0` |
| **img2pdf** | Convert PNG visualizations to PDF | `pip install img2pdf>=0.4.4` |
| **python-pptx** | Automate PowerPoint generation | `pip install python-pptx>=0.6.21` |
| **xlsxwriter** | Faster Excel writing (alternative to openpyxl) | `pip install xlsxwriter>=3.1.0` |

---

## Verification

### Test 1: Check Python Version
```bash
python3 --version
# Expected: Python 3.8.x or higher
```

### Test 2: Check Package Installation
```bash
python3 -c "import pandas; print(f'pandas {pandas.__version__}')"
python3 -c "import numpy; print(f'numpy {numpy.__version__}')"
python3 -c "import scipy; print(f'scipy {scipy.__version__}')"
python3 -c "import openpyxl; print(f'openpyxl {openpyxl.__version__}')"
python3 -c "import matplotlib; print(f'matplotlib {matplotlib.__version__}')"
python3 -c "import seaborn; print(f'seaborn {seaborn.__version__}')"
```

**Expected:** Each should print version number without errors

### Test 3: Run Help Command
```bash
python3 batch_evaluation.py --help
```

**Expected:** Usage instructions displayed

### Test 4: Run Sample Evaluation
```bash
# Test with your sample data
python3 batch_evaluation.py \
  --input sample_data.csv \
  --user TESTUSER \
  --output test_output.xlsx
```

**Expected:** Excel file created without errors

---

## Troubleshooting

### Issue 1: "ModuleNotFoundError: No module named 'pandas'"

**Cause:** Package not installed

**Solution:**
```bash
pip install pandas numpy scipy openpyxl matplotlib seaborn
```

---

### Issue 2: "error: externally-managed-environment"

**Cause:** Python 3.11+ on Debian/Ubuntu restricts pip installs

**Solutions:**

**Option A:** Use --break-system-packages flag
```bash
pip install -r requirements.txt --break-system-packages
```

**Option B:** Use virtual environment (recommended)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Option C:** Use apt packages (limited availability)
```bash
sudo apt install python3-pandas python3-numpy python3-scipy \
  python3-matplotlib python3-seaborn python3-openpyxl
```

---

### Issue 3: "Permission denied" when installing

**Cause:** No write access to system Python directories

**Solution:** Use --user flag
```bash
pip install -r requirements.txt --user
```

---

### Issue 4: "Could not find a version that satisfies the requirement"

**Cause:** pip is outdated

**Solution:** Upgrade pip
```bash
pip install --upgrade pip
# Then retry
pip install -r requirements.txt
```

---

### Issue 5: "ImportError: cannot import name 'XXX' from 'pandas'"

**Cause:** pandas version too old

**Solution:** Upgrade pandas
```bash
pip install --upgrade pandas>=2.0.0
```

---

### Issue 6: Visualization errors (matplotlib)

**Cause:** Missing system dependencies for matplotlib

**Linux Solution:**
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# CentOS/RHEL
sudo yum install python3-tkinter
```

**macOS Solution:**
```bash
brew install python-tk
```

**Windows Solution:**
- Reinstall Python with "tcl/tk" option checked

---

### Issue 7: Excel files won't open

**Cause:** openpyxl not installed or corrupted

**Solution:**
```bash
pip uninstall openpyxl
pip install openpyxl>=3.1.0
```

---

### Issue 8: Out of memory errors

**Cause:** Processing very large datasets (10,000+ users)

**Solution:**
- Process in batches (filter CSV first)
- Increase system memory
- Use CSV format instead of Excel
- Disable visualizations for large batches

---

## Platform-Specific Notes

### Google Cloud Shell
```bash
# GCP Cloud Shell has Python 3 pre-installed
# Use --break-system-packages flag
pip install -r requirements.txt --break-system-packages
```

### AWS Cloud9
```bash
# Use virtual environment recommended
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Azure Cloud Shell
```bash
# Python 3 available by default
# May need --user flag
pip install -r requirements.txt --user
```

### Windows
```bash
# Use Command Prompt or PowerShell
# Ensure Python added to PATH during installation
python -m pip install -r requirements.txt
```

---

## Uninstallation

### Method 1: Remove packages
```bash
pip uninstall pandas numpy scipy openpyxl matplotlib seaborn python-dateutil -y
```

### Method 2: Delete virtual environment (if used)
```bash
# Just delete the folder
rm -rf promptquest_env/
```

### Method 3: Keep packages, remove files only
```bash
# Delete project files
rm batch_evaluation.py learning_metrics.py gaming_detection.py
rm requirements.txt
```

---

## Upgrade Instructions

### Upgrade all packages
```bash
pip install --upgrade -r requirements.txt
```

### Upgrade specific package
```bash
pip install --upgrade pandas
pip install --upgrade matplotlib
```

### Check for outdated packages
```bash
pip list --outdated
```

---

## Minimal Installation (No Visualizations)

If you don't need visualizations, skip matplotlib/seaborn:

```bash
# Minimal requirements
pip install pandas>=2.0.0
pip install numpy>=1.24.0
pip install scipy>=1.10.0
pip install openpyxl>=3.1.0

# Then use WITHOUT --visualize flag
python batch_evaluation.py -i data.csv -o results.xlsx
# (No --visualize = no matplotlib needed)
```

**Saves:** ~45 MB disk space

---

## Offline Installation

### Step 1: Download packages on internet-connected machine
```bash
pip download -r requirements.txt -d packages/
```

### Step 2: Transfer `packages/` folder to offline machine

### Step 3: Install from local packages
```bash
pip install --no-index --find-links=packages/ -r requirements.txt
```

---

## Development Installation

For developers who want to modify the code:

```bash
# Install in editable mode
pip install -e .

# Install with development dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black flake8 mypy
```

---

## Docker Installation (Complete Example)

```dockerfile
# Dockerfile
FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY batch_evaluation.py .
COPY learning_metrics.py .
COPY gaming_detection.py .

# Create output directory
RUN mkdir -p /app/outputs

# Set entrypoint
ENTRYPOINT ["python", "batch_evaluation.py"]
CMD ["--help"]
```

```bash
# Build
docker build -t promptquest:latest .

# Run
docker run -v $(pwd)/data:/data -v $(pwd)/outputs:/app/outputs \
  promptquest:latest \
  --input /data/attempts.csv \
  --output /app/outputs/results.xlsx \
  --visualize
```

---

## FAQ

**Q: Do I need to install anything besides Python?**  
A: No, just Python 3.8+ and pip. All other dependencies are Python packages.

**Q: Can I use conda instead of pip?**  
A: Yes! `conda install pandas numpy scipy openpyxl matplotlib seaborn`

**Q: What if my organization blocks PyPI?**  
A: Use offline installation method above, or ask IT to whitelist PyPI.

**Q: Do I need admin/root access?**  
A: No, use `--user` flag or virtual environment.

**Q: How much disk space is needed?**  
A: ~150 MB for packages, plus ~3 MB per user for visualizations.

**Q: Can I run this on Python 2.7?**  
A: No, Python 3.8+ is required.

**Q: Are there any GPU requirements?**  
A: No, runs on CPU only.

---

## Getting Help

**Installation Issues:**
1. Check this guide's Troubleshooting section
2. Check package documentation:
   - pandas: https://pandas.pydata.org/docs/
   - matplotlib: https://matplotlib.org/stable/install/
3. Contact your IT department

**Application Issues:**
- See `batch_evaluation_guide.md`
- See `QUICK_REFERENCE.md`

---

**Version:** 1.1
**Last Updated:** February 2026
**Tested On:** Python 3.8, 3.9, 3.10, 3.11, 3.12
