FROM python:3.11-slim

WORKDIR /app

# Dependencias del sistema para OpenCV y WeasyPrint
RUN apt-get update && apt-get install -y \
    libglib2.0-0 libsm6 libxext6 libxrender-dev \
    libgl1-mesa-glx libglib2.0-dev \
    tesseract-ocr tesseract-ocr-spa \
    libpango-1.0-0 libpangocairo-1.0-0 \
    libcairo2 libffi-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000
