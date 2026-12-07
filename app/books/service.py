  # Applies book rules before database operations
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from app.books.models import Book
from app.books.models import repository
from app.books.schemas import BookCreate

class DuplicateISBNError(Exception):
    """Raised when a book with the same ISBN already exists in the database."""

class BookNotFountError(Exception):
  """raised when a requested book doesnot exist """

def create_book(session:Session,book_data:BookCreate)-> Book:
  existing_book=repository.get_book_by_isbn(session,book_data.isbn)

  if existing_book is not None:
    raise DuplicateISBNError("A book with this ISBN already exists")
    
  book=Book(**book_data.model_dump())
  repository.add_book(session,book)
  try:
    session.commit()
  except IntegrityError as exc:
    session.rollback()
    if repository.get_book_by_isbn(session, book_data.isbn) is not None:
          raise DuplicateISBNError(
              "A book with this ISBN already exists."
          ) from exc

    raise
  session.refresh(book)
  return book

def get_book(session:Session,book_id:int)->Book:
  book=repository.get_book_by_id(session,book_id)
  if book is None:
    raise BookNotFountError(f"Book {book_id} was not found")
  return book

def get_books(session:Session,offset:int=0,limit:int=100)->list[Book]:
  return repository.get_books(session,offset=offset,limit=limit)
