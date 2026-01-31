from pathlib import Path

def extract_text(file_path: str) -> str:
    """
    Extract text from uploaded documents.
    Supports: .txt, .md (extend later for pdf/docx)
    """

    path = Path(file_path)

    if not path.exists():
        return ""

    # TXT / MD files
    if path.suffix.lower() in [".txt", ".md"]:
        try:
            return path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return ""

    # Unsupported file types (safe fallback)
    return ""
