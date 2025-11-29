import logging
from app.scrapers.html_scraper import HTMLScraper
from app.scrapers.pdf_ingestor import PDFIngestor

logger = logging.getLogger(__name__)

class Ingestor:
    def __init__(self):
        self.html_scraper = HTMLScraper()
        self.pdf_ingestor = PDFIngestor()

    async def ingest(self, source: str) -> str:
        """
        Ingests content from a source URL. Detects if it's a PDF or HTML.
        """
        logger.info(f"Ingesting from source: {source}")
        source_lower = source.lower()
        
        if source_lower.endswith(".pdf"):
            # PDF ingestion is synchronous in our implementation for now
            return self.pdf_ingestor.ingest(source)
        else:
            return await self.html_scraper.scrape(source)
