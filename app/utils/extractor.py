# app/utils/extractor.py

import os

def extract_text(file_path: str) -> str:
    """
    Extract text from supported documents.
    Supported:
    - .txt
    - .pdf
    """

    if not os.path.exists(file_path):
        print("Extractor: file not found")
        return ""

    try:
        # TXT files
        if file_path.lower().endswith(".txt"):
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()

        # PDF files
        if file_path.lower().endswith(".pdf"):
            import PyPDF2

            text = ""
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

            return text.strip()

    except Exception as e:
        print("Extractor error:", e)
        return ""

    # Unsupported file type
    print("Extractor: unsupported file type")
    return ""
