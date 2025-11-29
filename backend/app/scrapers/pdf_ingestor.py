import io
import logging
import requests
from pypdf import PdfReader
from pdf2image import convert_from_bytes
import pytesseract

logger = logging.getLogger(__name__)

class PDFIngestor:
    def __init__(self):
        pass

    def ingest(self, url: str) -> str:
        """
        Downloads a PDF from a URL and extracts text, using OCR if necessary.
        """
        logger.info(f"Downloading PDF from: {url}")
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            pdf_content = response.content
            
            text = self._extract_text_pypdf(pdf_content)
            
            # Heuristic: If text is very short, it might be a scanned PDF
            if len(text.strip()) < 50:
                logger.info("Low text content detected, attempting OCR...")
                text = self._extract_text_ocr(pdf_content)
            
            return text
        except Exception as e:
            logger.error(f"Error ingesting PDF {url}: {e}")
            raise

    def _extract_text_pypdf(self, content: bytes) -> str:
        text = ""
        try:
            reader = PdfReader(io.BytesIO(content))
            for page in reader.pages:
                text += page.extract_text() + "\n"
        except Exception as e:
            logger.warning(f"PyPDF extraction failed: {e}")
        return text

    def _extract_text_ocr(self, content: bytes) -> str:
        text = ""
        try:
            # Convert PDF to images
            images = convert_from_bytes(content)
            for image in images:
                text += pytesseract.image_to_string(image) + "\n"
        except Exception as e:
            logger.error(f"OCR extraction failed: {e}")
            # If OCR fails (e.g. missing poppler/tesseract), return what we have or empty
        return text
