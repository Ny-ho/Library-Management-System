   # Defines the book-related API endpoints
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session

from app.books import service
from app.books.schemas import BookCreate, BookResponse
from app.database import get_session

router=APIRouter(prefix="/books", tags=["books"])

@router.post("/",response_model=BookResponse,status_code=201)
def create_book(
    book_data: BookCreate,
    session: Session = Depends(get_session),
):
    return service.create_book(session, book_data)



@router.get("/", response_model=list[BookResponse])
def get_books(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    session: Session = Depends(get_session),
):
    return service.get_books(session, offset, limit)
#What it accomplishes: Lets a client fetch books in chunks instead of dumping the entire table at once.

@router.get("/{book_id}",response_model=BookResponse)
def get_book(
   book_id:int,
   session:Session=Depends(get_session),
):
   book=service.get_book(session,book_id)

   if book is None:
      raise HTTPException(status_code=404,detail="Book not found")

   return book