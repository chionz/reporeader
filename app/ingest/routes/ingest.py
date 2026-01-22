from fastapi import APIRouter, HTTPException
from app.ingest.schema.ingest import (
    IngestRepoRequest,
    IngestRepoResponse
)
from app.ingest.services.ingest_service_controller import ingest_repo

ingest_router = APIRouter(prefix="/ingest", tags=["Ingest"])


@ingest_router.post("/", response_model=IngestRepoResponse)
def ingest_repository(payload: IngestRepoRequest):
    """ This endpoint takes github url processes it and return a single text file  """
    try:
        output_path, profile, chunk_path = ingest_repo(str(payload.repo_url))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    return IngestRepoResponse(
        message="Repository ingested successfully",
        digest_path=str(output_path),
        chunks_info=chunk_path, 
        profiler=profile.__dict__,
    )


