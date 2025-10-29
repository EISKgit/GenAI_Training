from logging_config import setup_logger
import pdfplumber
import docx
from typing import Optional



logger = setup_logger()

class FileHandling:
    """Handles text extraction from different file types with error handling and logging."""

    def __init__(self, encoding: str = "utf-8"):
        self.encoding = encoding

    def load_text(self,path: str) -> str:
        """Load plain text files"""

        try:
            with open(path, "r", encoding=self.encoding) as f:
                data =f.read()

            logger.info(f"Loaded text file: {path} ({len(data)} chars)")
            return data
        except Exception as e:
            logger.error(f"Error reading text file {path}: {e}")
            raise


    def load_pdf(self,path: str) -> str:
        """Extract text from a PDF using pdfplumber."""

        try:
            text =[]
            with pdfplumber.open(path) as pdf:
                for i, page in enumerate(pdf.pages):
                    content = page.extract_text() or ""
                    logger.debug(f"Extracted page {i+1}: {len(content)} chars")
                    text.append(content)
            result = "\n".join(text)
            logger.info(f"Loaded PDF: {path} ({len(result)} chars)")
            return result
        except Exception as e:
            logger.error(f"Error reading PDF {path}: {e}")
            raise

    def load_docx(self, path: str) -> str:
        """Extract text from DOCX documnets"""
        try:
            document = docx.Document(path)
            text = "\n".join(p.text for p in document.paragraphs)
            logger.info(f"Loaded DOCX: {path} ({len(text)} chars)")
            return text
        except Exception as e:
            logger.error(f"Error reading DOCX {path}: {e}")
            raise

    def load(self, path: str) -> Optional[str]:
        """Auto-detect file type and load accordingly."""
        if path.endswith(".txt"):
            return self.load_text(path)
        elif path.endswith(".pdf"):
            return self.load_pdf(path)
        elif path.endswith(".docx"):
            return self.load_docx(path)
        else:
            logger.warning(f"Unsupported file format: {path}")
            return None
