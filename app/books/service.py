# Handles basic book actions using the repository.

from sqlmodel import Session

from app.books import repository
from app.books.models import Book
from app.books.schemas import BookCreate


def create_book(session: Session, book_data: BookCreate) -> Book:
    book = Book(**book_data.model_dump())
    repository.add_book(session, book)
    session.commit()
    session.refresh(book)
    return book


def get_book(session: Session, book_id: int) -> Book | None:
    return repository.get_book_by_id(session, book_id)


def get_books(session: Session, offset: int = 0, limit: int = 100) -> list[Book]:
    return repository.get_books(session, offset, limit)