from pydantic import BaseModel, HttpUrl
from typing import Dict, Any

class IngestRepoRequest(BaseModel):
    repo_url: HttpUrl

class IngestRepoResponse(BaseModel):
    message: str
    digest_path: str
    chunks_info: Dict[str, Any]
    profiler: Dict[str, Any]
