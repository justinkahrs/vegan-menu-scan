from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from dotenv import load_dotenv
from app.models import AnalysisResult
from app.ingestor import Ingestor
from app.extractor import Extractor
from app.analyzer import Analyzer
from app.reporter import Reporter

load_dotenv()

app = FastAPI(title="Vegan Menu Analyzer")

ingestor = Ingestor()
extractor = Extractor()
analyzer = Analyzer()
reporter = Reporter()

@app.get("/")
async def root():
    return {"message": "Vegan Menu Analyzer API is running"}

@app.post("/analyze", response_model=AnalysisResult)
async def analyze_menu(url: str):
    try:
        # 1. Ingest
        content = await ingestor.ingest(url)
        
        # 2. Extract
        menu = await extractor.extract(content, source_url=url)
        
        # 3. Analyze
        result = await analyzer.analyze(menu)
        
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analyze/html", response_class=HTMLResponse)
async def analyze_menu_html(url: str):
    try:
        # Re-using logic (in a real app, we'd cache or separate service layer)
        content = await ingestor.ingest(url)
        menu = await extractor.extract(content, source_url=url)
        result = await analyzer.analyze(menu)
        
        return reporter.generate_html_report(result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
