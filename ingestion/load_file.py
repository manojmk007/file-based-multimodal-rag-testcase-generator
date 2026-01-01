import pdfplumber
from docx import Document

def load_file(file):
    if isinstance(file, str):
        path = file
        if path.endswith(".pdf"):
            with pdfplumber.open(path) as pdf:
                text = "\n".join([p.extract_text() for p in pdf.pages if p.extract_text()])
            return text
        elif path.endswith(".docx"):
            doc = Document(path)
            return "\n".join([p.text for p in doc.paragraphs])
        elif path.endswith(".md"):
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
    else:
        name = file.name
        if name.endswith(".pdf"):
            with pdfplumber.open(file) as pdf:
                text = "\n".join([p.extract_text() for p in pdf.pages if p.extract_text()])
            return text
        elif name.endswith(".docx"):
            doc = Document(file)
            return "\n".join([p.text for p in doc.paragraphs])
        elif name.endswith(".md"):
            return file.read().decode("utf-8")
    return ""
