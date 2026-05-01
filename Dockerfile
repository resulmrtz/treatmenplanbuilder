# natural.clinic — Proposal Generation Service
# Production-ready Docker image with WeasyPrint + Flask

FROM python:3.11-slim

# Install system dependencies for WeasyPrint (PDF rendering)
RUN apt-get update && apt-get install -y \
    libpango-1.0-0 \
    libpangoft2-1.0-0 \
    libharfbuzz0b \
    libcairo2 \
    libgdk-pixbuf2.0-0 \
    libffi-dev \
    fonts-dejavu \
    fonts-liberation \
    fonts-noto \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies first (layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY proposals/ ./proposals/

# Set Python path
ENV PYTHONPATH=/app/proposals
ENV PYTHONUNBUFFERED=1

# Output directory for PDFs (mounted as volume in production)
RUN mkdir -p /tmp/proposals
ENV OUTPUT_DIR=/tmp/proposals

# Healthcheck
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s \
    CMD python -c "import requests; requests.get('http://localhost:5000/health')" || exit 1

EXPOSE 5000

# Production entry point — gunicorn with 2 workers, 120s timeout for large PDFs
CMD ["gunicorn", \
     "--bind", "0.0.0.0:5000", \
     "--workers", "2", \
     "--timeout", "120", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "proposals.integration.webhook_server:app"]
