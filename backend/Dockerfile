# Use Python base image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy only requirements first (to leverage Docker caching)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the backend code
COPY . .

# Create model directory (if not exists)
RUN mkdir -p /app/model

# Expose backend port
EXPOSE 8000

# Command to start FastAPI server
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

