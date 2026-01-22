from typing import List, Dict
from pathlib import Path

# Adjust chunk size depending on LLM model
CHUNK_SIZE = 2000  # characters
CHUNK_OVERLAP = 200

def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    """Splits text into overlapping chunks."""
    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = min(start + chunk_size, text_len)
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks

def chunk_repo(collected_files: List[Dict]) -> List[Dict]:
    """
    collected_files: [
        {"file_path": "app/main.py", "content": "file content here"}
    ]
    Returns list of chunk dicts:
    [
        {"file_path": ..., "chunk": ..., "chunk_index": ...}
    ]
    """
    all_chunks = []

    for file in collected_files:
        content = file["content"]
        file_path = file["file_path"]
        chunks = chunk_text(content)
        for idx, chunk in enumerate(chunks):
            all_chunks.append({
                "file_path": str(file_path),
                "chunk_index": idx,
                "chunk": chunk
            })

    return all_chunks
