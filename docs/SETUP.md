# Setup & Deployment Guide

## Prerequisites
- Python 3.9+
- Node.js 16+
- OpenAI API Key
- Tesseract OCR (optional, for scanned PDFs)

## Installation

### 1. Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

### 2. Frontend
```bash
cd frontend
npm install
```

## Running Locally

### 1. Start Backend
```bash
# In backend/ directory
# Copy the example env file and add your key
cp .env.example .env
# Edit .env and set OPENAI_API_KEY

uvicorn app.main:app --reload --port 8000
```

### 2. Start Frontend
```bash
# In frontend/ directory
npm run dev
```
Access the UI at `http://localhost:5173`.

## Testing
To run the backend test flow (requires dependencies):
```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)/backend
python3 backend/test_flow.py
```
