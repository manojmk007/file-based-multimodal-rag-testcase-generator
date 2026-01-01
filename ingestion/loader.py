import pdfplumber
from docx import Document
from PIL import Image
import pytesseract
import os
import io

# Optional: set Tesseract path (Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def load_file(file):
    """
    Supports:
    - PDF
    - DOCX
    - Markdown / TXT
    - PNG / JPG (OCR)
    """

    filename = file.name.lower()

    # ---------- PDF ----------
    if filename.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text.strip()

    # ---------- DOCX ----------
    elif filename.endswith(".docx"):
        doc = Document(file)
        return "\n".join(p.text for p in doc.paragraphs)

    # ---------- MARKDOWN / TEXT ----------
    elif filename.endswith(".md") or filename.endswith(".txt"):
        return file.read().decode("utf-8")

    # ---------- IMAGE (OCR) ----------
    elif filename.endswith((".png", ".jpg", ".jpeg")):
        image = Image.open(file)
        extracted_text = pytesseract.image_to_string(image)
        return extracted_text.strip()

    else:
        raise ValueError(f"Unsupported file type: {filename}")
