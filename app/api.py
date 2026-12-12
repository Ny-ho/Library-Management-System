  # Collects and registers the feature routers
from fastapi import APIRouter
from app.books.router import router as books_router
api_router=APIRouter()
api_router.include_router(books_router)