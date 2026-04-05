import pandas as pd
from pypdf import PdfReader
from docx import Document


def process_excel(file_path: str):
    df = pd.read_excel(file_path)

    documents = []
    for _, row in df.iterrows():
        row_text = " | ".join([f"{col}: {row[col]}" for col in df.columns])
        documents.append(row_text)

    return documents


def process_csv(file_path: str):
    df = pd.read_csv(file_path)

    documents = []
    for _, row in df.iterrows():
        row_text = " | ".join([f"{col}: {row[col]}" for col in df.columns])
        documents.append(row_text)

    return documents


def process_pdf(file_path: str):
    reader = PdfReader(file_path)

    documents = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            documents.append(text)

    return documents

def process_docx(file_path: str):
    doc = Document(file_path)

    documents = []
    for para in doc.paragraphs:
        if para.text.strip():
            documents.append(para.text)

    return documents

def process_file(file_path: str, ext: str):
    if ext in [".xlsx", ".xls"]:
        return process_excel(file_path)

    elif ext == ".csv":
        return process_csv(file_path)

    elif ext == ".pdf":
        return process_pdf(file_path)
    
    elif ext == ".docx":
        return process_docx(file_path)

    else:
        raise ValueError("Unsupported file type")
    
