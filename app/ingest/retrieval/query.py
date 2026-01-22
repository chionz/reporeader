from typing import List, Dict

def retrieve_chunks(chunks: List[Dict], query: str, top_k: int = 5) -> List[Dict]:
    """
    Naive keyword search for now.
    Later, replace with embedding similarity search.
    """
    matched = []
    query_lower = query.lower()
    for chunk in chunks:
        if query_lower in chunk["chunk"].lower():
            matched.append(chunk)
        if len(matched) >= top_k:
            break
    return matched
