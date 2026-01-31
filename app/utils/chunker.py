def chunk_text(text: str, chunk_size: int = 500, overlap: int = 100):
    if not text or not isinstance(text, str):
        return []

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap

    return chunks
