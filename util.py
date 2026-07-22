import os
from pypdf import PdfReader
import docx2txt

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text=""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text
def extract_text_from_docx(file_path):
    text = docx2txt.process(file_path)
    return text
def extract_text(uploaded_file):
    ext = os.path.splittext(uploaded_file.name)[1].lower()
    if ext == ".pdf":
        return extract_text_from_pdf(uploaded_file)
    elif ext == ".docx":
        return extract_text_from_docx(uploaded_file)
    else:
        raise ValueError("Unsupported file format. Please upload a PDF or DOCX file.")
