# =====================================================================
# Stage 1: Build dependencies
# =====================================================================
FROM python:3.11-slim AS builder

WORKDIR /app

# Prevent Python from writing .pyc files to disk and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install compiler dependencies if needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies to a temporary folder
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt


# =====================================================================
# Stage 2: Final lightweight image
# =====================================================================
FROM python:3.11-slim AS runner

WORKDIR /app

# Setup env path to include user-installed python scripts
ENV PATH=/home/appuser/.local/bin:$PATH
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Create a non-privileged user to run the app safely
RUN useradd --create-home appuser
USER appuser

# Copy installed libraries and code from builder stage
COPY --from=builder --chown=appuser:appuser /root/.local /home/appuser/.local
COPY --chown=appuser:appuser . .

# Expose port (adjust to match your application configuration)
EXPOSE 8080

# Command to execute (e.g., run a Flask/FastAPI/Uvicorn server)
CMD ["python", "app.py"]
