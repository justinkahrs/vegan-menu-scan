# Architecture Documentation

## Overview
The Vegan Menu Analyzer is a system designed to ingest restaurant menus, analyze them for vegan suitability using LLMs and heuristics, and generate actionable reports.

## Components

### 1. Backend (FastAPI)
- **Ingestor**: Orchestrates fetching content from URLs or PDFs.
  - `HTMLScraper`: Uses Playwright to scrape dynamic websites.
  - `PDFIngestor`: Uses `pypdf` and `pytesseract` (OCR) to extract text from PDFs.
- **Extractor**: Normalizes raw content into a structured `Menu` object.
  - Uses heuristics to identify sections and items.
- **Analyzer**: The core logic engine.
  - **RulesEngine**: Applies fast, keyword-based rules to identify obvious non-vegan items.
  - **Classifier**: Uses OpenAI's LLM to classify ambiguous items and suggest modifications.
- **Reporter**: Generates JSON and HTML reports from `AnalysisResult`.

### 2. Frontend (React)
- **Tech Stack**: Vite, React, Tailwind CSS.
- **Features**:
  - URL input form.
  - Real-time analysis status.
  - Interactive report view with filtering and summaries.
- **Communication**: Proxies requests to `/api` to the backend.

## Data Flow
1. User submits URL via Frontend.
2. Frontend calls `POST /analyze?url=...`.
3. Backend `Ingestor` fetches content.
4. `Extractor` parses content into `Menu`.
5. `Analyzer` iterates through items:
   - Checks Rules.
   - If ambiguous, calls LLM.
6. `Reporter` formats the result.
7. Backend returns JSON.
8. Frontend renders the report.

## Deployment
- Backend: Docker container with Python and Playwright browsers.
- Frontend: Static files served by Nginx or similar, or same container.
