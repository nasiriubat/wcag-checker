# Installation Guide

This guide provides step-by-step instructions for installing and running the WCAG Accessibility Checker using both Docker and non-Docker methods.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Method 1: Docker Installation (Recommended)](#method-1-docker-installation-recommended)
- [Method 2: Non-Docker Installation](#method-2-non-docker-installation)
- [Post-Installation Setup](#post-installation-setup)
- [Troubleshooting](#troubleshooting)
- [Verification](#verification)

## Prerequisites

### For Docker Installation
- **Docker** (version 20.10 or higher)
  - [Install Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/)
  - [Install Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/)
  - [Install Docker Engine for Linux](https://docs.docker.com/engine/install/)
- **Docker Compose** (version 2.0 or higher, usually included with Docker Desktop)

### For Non-Docker Installation
- **Python** 3.8 or higher
  - Check version: `python --version` or `python3 --version`
  - [Download Python](https://www.python.org/downloads/)
- **pip** (Python package manager, usually included with Python)
- **Git** (optional, for cloning the repository)

---

## Method 1: Docker Installation (Recommended)

Docker installation is the easiest and most reliable method. It handles all dependencies automatically and ensures consistent behavior across different systems.

### Step 1: Clone or Download the Project

If you have Git installed:
```bash
git clone <repository-url>
cd wcag-checker
```

Or download and extract the project ZIP file.

### Step 2: Navigate to Project Directory

```bash
cd wcag-checker
```

### Step 3: Configure Port (Optional)

Create a `.env` file in the project root to customize the port (default is 5000):

```env
PORT=5000
FLASK_ENV=production
```

**Note:** If you don't create a `.env` file, the application will use port 5000 by default.

### Step 4: Build and Run with Docker Compose

**Option A: Using Docker Compose (Recommended)**

```bash
# Build and start the container
docker-compose up --build

# Or run in detached mode (background)
docker-compose up -d --build
```

**Option B: Using Docker directly**

```bash
# Build the Docker image
docker build -t wcag-checker .

# Run the container (use PORT from .env or default to 5000)
docker run -d \
  --name wcag-checker \
  --env-file .env \
  -p ${PORT:-5000}:${PORT:-5000} \
  -v $(pwd)/instance:/app/instance \
  -e PORT=${PORT:-5000} \
  wcag-checker
```

**Note:** For direct Docker usage, ensure your `.env` file exists or set PORT as an environment variable.

### Step 5: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

**Note:** If you changed the PORT in your `.env` file, use that port instead (e.g., `http://localhost:8080`).

### Step 6: Verify Installation

1. You should see the WCAG Checker home page
2. Try starting a test scan with a simple URL
3. Check that the scan completes successfully

### Docker Commands Reference

**View logs:**
```bash
docker-compose logs -f
# Or for direct Docker:
docker logs -f wcag-checker
```

**Stop the container:**
```bash
docker-compose down
# Or for direct Docker:
docker stop wcag-checker
```

**Restart the container:**
```bash
docker-compose restart
# Or for direct Docker:
docker restart wcag-checker
```

**Remove container and volumes:**
```bash
docker-compose down -v
# Or for direct Docker:
docker rm -f wcag-checker
```

**Rebuild after code changes:**
```bash
docker-compose up --build
```

---

## Method 2: Non-Docker Installation

This method installs the application directly on your system. Suitable for development or when Docker is not available.

### Step 1: Clone or Download the Project

If you have Git installed:
```bash
git clone <repository-url>
cd wcag-checker
```

Or download and extract the project ZIP file.

### Step 2: Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt, indicating the virtual environment is active.

### Step 3: Install Python Dependencies

```bash
# Upgrade pip first
pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

### Step 4: Install Playwright Browsers

The application requires Chromium browser for Playwright:

```bash
playwright install chromium
```

**Note:** On Linux, you may also need to install system dependencies:
```bash
playwright install-deps chromium
```

### Step 5: Initialize the Database

```bash
python app.py
```

This will:
- Create the `instance` directory if it doesn't exist
- Initialize the SQLite database (`wcag_checker.db`)
- Start the Flask development server

Press `Ctrl+C` to stop the server after database initialization.

### Step 6: Run the Application

**Development Mode:**
```bash
python app.py
```

The application will start on `http://localhost:5000`

**Production Mode (using Gunicorn):**

First install Gunicorn:
```bash
pip install gunicorn
```

Then run:
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:create_app()
```

### Step 7: Access the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

### Step 8: Verify Installation

1. You should see the WCAG Checker home page
2. Try starting a test scan with a simple URL
3. Check that the scan completes successfully

---

## Post-Installation Setup

### Environment Variables (Optional)

Create a `.env` file in the project root for optional configuration:

```env
# Port Configuration (defaults to 5000 if not set)
PORT=5000

# Flask Configuration
FLASK_ENV=production
FLASK_APP=app.py

# OpenAI API Key (for AI-powered fix suggestions)
OPENAI_API_KEY=your_openai_api_key_here

# Database Configuration (optional, defaults to SQLite)
# DATABASE_URL=sqlite:///wcag_checker.db
```

**For Docker:** 
- The `.env` file is automatically loaded by `docker-compose.yml`
- PORT from `.env` is used for both host and container port mapping
- All environment variables in `.env` are passed to the container

**For Non-Docker:** 
- The `.env` file is automatically loaded by `python-dotenv`
- PORT from `.env` is used when running `python app.py`

### Database Location

- **Docker:** Database is stored in `./instance/wcag_checker.db` (persisted via volume)
- **Non-Docker:** Database is stored in `./instance/wcag_checker.db`

### First Scan

1. Navigate to `http://localhost:5000` (or the port specified in your `.env` file)
2. Enter a URL (e.g., `https://example.com/sitemap.xml`)
3. Select scan type:
   - **Sitemap**: For scanning all URLs in a sitemap
   - **Domain Crawl**: For crawling a website starting from a URL
   - **Single Page**: For scanning just one page
4. Click "Start Scan"
5. Wait for the scan to complete
6. View results and violations

---

## Troubleshooting

### Docker Issues

**Problem: Port 5000 already in use**

**Solution:**

**Option 1: Change port via .env file (Recommended)**
```bash
# Create or edit .env file
echo "PORT=5001" > .env

# Restart Docker Compose
docker-compose down
docker-compose up --build
```

**Option 2: Stop the process using port 5000**
```bash
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
```

**Option 3: Manually change port in docker-compose.yml**
```yaml
ports:
  - "5001:5001"  # Change both host and container port
environment:
  - PORT=5001
```

**Problem: Container fails to start**

**Solution:**
```bash
# Check logs
docker-compose logs

# Rebuild without cache
docker-compose build --no-cache

# Check if port is available
docker ps -a
```

**Problem: Database not persisting**

**Solution:**
- Ensure volume is mounted in `docker-compose.yml`:
  ```yaml
  volumes:
    - ./instance:/app/instance
  ```
- Check file permissions on the `instance` directory

**Problem: Playwright browser not found in Docker**

**Solution:**
- The Dockerfile should install Chromium automatically
- If issues persist, rebuild the image:
  ```bash
  docker-compose build --no-cache
  ```

### Non-Docker Issues

**Problem: `python: command not found`**

**Solution:**
- Use `python3` instead of `python`
- Ensure Python is installed and in your PATH
- On Windows, try `py` command

**Problem: `pip: command not found`**

**Solution:**
```bash
# Windows
python -m pip install -r requirements.txt

# Linux/Mac
python3 -m pip install -r requirements.txt
```

**Problem: Playwright installation fails**

**Solution:**
```bash
# Install system dependencies first (Linux)
playwright install-deps chromium

# Then install browser
playwright install chromium

# If still failing, try with sudo (Linux)
sudo playwright install chromium
```

**Problem: Permission denied errors**

**Solution:**
```bash
# Linux/Mac: Fix permissions
chmod +x venv/bin/activate
chmod 755 instance/

# Or use sudo if necessary (not recommended)
sudo python app.py
```

**Problem: Database initialization fails**

**Solution:**
```bash
# Ensure instance directory exists
mkdir -p instance

# Check write permissions
chmod 755 instance

# Try manual initialization
python -c "from app import create_app; app = create_app(); app.app_context().push(); from extensions import db; db.create_all()"
```

**Problem: Port 5000 already in use**

**Solution:**

**Option 1: Change port via .env file (Recommended)**
```bash
# Create or edit .env file
echo "PORT=5001" > .env

# Restart the application
python app.py
```

**Option 2: Stop the process using port 5000**
```bash
# Windows:
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
```

**Option 3: Set PORT as environment variable**
```bash
# Windows:
set PORT=5001
python app.py

# Linux/Mac:
export PORT=5001
python app.py
```

**Problem: Import errors**

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Problem: PDF generation fails**

**Solution:**
- Ensure Playwright Chromium is installed:
  ```bash
  playwright install chromium
  ```
- Check that all system dependencies are installed
- Verify browser installation:
  ```bash
  playwright install --help
  ```

### General Issues

**Problem: Scans hang or timeout**

**Solution:**
- Check network connectivity
- Verify URLs are accessible
- Increase timeout in `scanner/wcag_runner.py` if needed
- Check browser console for errors

**Problem: AI suggestions not working**

**Solution:**
- Verify `OPENAI_API_KEY` is set correctly
- Check API key has credits/quota
- Review error messages in browser console
- Ensure `openai` package is installed

**Problem: Slow performance**

**Solution:**
- Use Docker for better resource management
- Increase Docker memory allocation
- Close other resource-intensive applications
- Consider using production server (Gunicorn) instead of Flask dev server

---

## Verification

### Quick Test

1. **Start the application** (Docker or non-Docker)
2. **Open browser** to `http://localhost:5000` (or the port specified in your `.env` file)
3. **Start a test scan:**
   - URL: `https://example.com`
   - Type: Single Page
   - Click "Start Scan"
4. **Verify:**
   - Scan completes successfully
   - Results page shows violations (if any)
   - PDF export works
   - CSV export works

### System Check Script

Create a test script `test_installation.py`:

```python
#!/usr/bin/env python
"""Test script to verify installation"""

import sys

def test_imports():
    """Test all required imports"""
    try:
        import flask
        import flask_sqlalchemy
        import playwright
        import axe_core_python
        import beautifulsoup4
        import requests
        print("✓ All Python packages imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_playwright():
    """Test Playwright installation"""
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            browser.close()
        print("✓ Playwright Chromium working")
        return True
    except Exception as e:
        print(f"✗ Playwright error: {e}")
        return False

def test_database():
    """Test database initialization"""
    try:
        from app import create_app
        from extensions import db
        app = create_app()
        with app.app_context():
            db.create_all()
        print("✓ Database initialization successful")
        return True
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False

if __name__ == "__main__":
    print("Testing WCAG Checker Installation...\n")
    
    results = [
        test_imports(),
        test_playwright(),
        test_database()
    ]
    
    if all(results):
        print("\n✓ All tests passed! Installation is correct.")
        sys.exit(0)
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        sys.exit(1)
```

Run the test:
```bash
python test_installation.py
```

---

## Next Steps

After successful installation:

1. **Read the [README.md](README.md)** for usage instructions
2. **Check [WCAG_VIOLATIONS.md](WCAG_VIOLATIONS.md)** to understand what violations are detected
3. **Configure OpenAI API** (optional) for AI-powered fix suggestions
4. **Start scanning** your websites for accessibility issues

## Support

If you encounter issues not covered in this guide:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review application logs
3. Check GitHub issues (if applicable)
4. Verify all prerequisites are met

---

## System Requirements

### Minimum Requirements

- **CPU**: 2 cores
- **RAM**: 2GB
- **Disk**: 1GB free space
- **Network**: Internet connection for scanning websites

### Recommended Requirements

- **CPU**: 4+ cores
- **RAM**: 4GB+
- **Disk**: 5GB+ free space
- **Network**: Stable internet connection

### Browser Requirements (for accessing the web interface)

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Any modern browser with JavaScript enabled

---

## Uninstallation

### Docker Method

```bash
# Stop and remove containers
docker-compose down

# Remove images
docker rmi wcag-checker

# Remove volumes (including database)
docker-compose down -v
```

### Non-Docker Method

```bash
# Deactivate virtual environment
deactivate

# Remove virtual environment
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows

# Remove database (optional)
rm -rf instance/  # Linux/Mac
rmdir /s instance  # Windows

# Remove project files
cd ..
rm -rf wcag-checker  # Linux/Mac
rmdir /s wcag-checker  # Windows
```

---

**Installation complete!** You're ready to start scanning websites for WCAG compliance. 🎉

