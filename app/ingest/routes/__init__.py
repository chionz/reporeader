from fastapi import APIRouter

from app.ingest.routes.ingest import ingest_router
from app.ingest.routes.chunks import chunk_router

# Declare route prefix
api_routes = APIRouter(prefix="/api")

# Include routes 
api_routes.include_router(ingest_router)
api_routes.include_router(chunk_router)