FROM python:3.11-slim

WORKDIR /app

# Install dependencies first (layer caching)
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
COPY requirements-server.txt .
RUN pip install --no-cache-dir -r requirements-server.txt

# Copy all source files
COPY . .

# HF Spaces requires port 7860
EXPOSE 7860

# Run the FastAPI server
CMD ["uvicorn", "server.app:app", "--host", "0.0.0.0", "--port", "7860"]
