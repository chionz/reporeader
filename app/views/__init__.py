from fastapi import APIRouter

from app.views.homepage.home import home_router

# Declare route prefix
view_routes = APIRouter()

# Include routes 
view_routes.include_router(home_router)