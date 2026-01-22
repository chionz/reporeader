from fastapi import APIRouter, HTTPException
from pathlib import Path
import json

from app.ingest.retrieval.query import retrieve_chunks

chunk_router = APIRouter(prefix="/chunks", tags=["Chunks"])


@chunk_router.post("/retrieve")
def return_repo_chunks(
    repo_chunks_path: str,
    query: str,
    top_k: int = 5
):
    """
    Retrieve relevant chunks from a repo based on a query
    """

    chunks_path = Path(repo_chunks_path)

    if not chunks_path.exists():
        raise HTTPException(
            status_code=404,
            detail="repo_chunks.json not found"
        )

    try:
        with open(chunks_path, "r", encoding="utf-8") as f:
            chunks = json.load(f)
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Failed to load chunks: {str(e)}"
        )

    results = retrieve_chunks(chunks, query, top_k)

    return {
        "query": query,
        "matches": len(results),
        "results": results
    }
