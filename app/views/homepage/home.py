from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from app.utils.config import templates_env

home_router = APIRouter(tags=["Home"])

@home_router.get("/", response_class=HTMLResponse, tags=["Home"])
def index(request: Request):
    """main page"""
    
    template = templates_env.get_template("index.html")
    return template.render({"request": request, 
                            "title": "Cartty Logistics", 
                            "templates_env": templates_env})