import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.views import view_routes 
from app.ingest.routes import api_routes 


app = FastAPI()

app.include_router(api_routes)
app.include_router(view_routes)

# Mount Statics
app.mount("/static", StaticFiles(directory="static"), name="static")

# This auto starts your API server
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=9000, reload=True)