# Use Python 3.12 slim image for better performance and smaller size
FROM python:3.12-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    FLASK_APP=app.py \
    FLASK_ENV=production

# Install system dependencies required for Playwright Chromium
# These are minimal dependencies needed for headless browser operation
RUN apt-get update && apt-get install -y --no-install-recommends \
    # Basic utilities
    wget \
    ca-certificates \
    # Playwright/Chromium dependencies
    libglib2.0-0 \
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libdbus-1-3 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libpango-1.0-0 \
    libcairo2 \
    libasound2 \
    # Font rendering for PDF generation
    fonts-liberation \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for better Docker layer caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Install Playwright and Chromium browser
# Using system dependencies already installed above
RUN playwright install chromium && \
    playwright install-deps chromium || true

# Create instance directory for SQLite database
RUN mkdir -p /app/instance

# Copy application code
COPY . .

# Ensure instance directory has proper permissions
RUN chmod 755 /app/instance

# Expose Flask port
EXPOSE 5000

# Health check to ensure the application is running
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost:5000/ || exit 1

# Create startup script
RUN echo '#!/bin/bash\n\
set -e\n\
python -c "from app import create_app; app = create_app(); app.app_context().push(); from extensions import db; db.create_all()"\n\
exec python app.py' > /app/start.sh && \
    chmod +x /app/start.sh

# Run the application
CMD ["/app/start.sh"]
