# Reads and writes book records in the database.. The repository handles database lookups and adds a book to the session
# User enters ISBN
#   → API route receives it
#   → route calls service
#   → service calls get_book_by_isbn(session, isbn)
#   → repository queries PostgreSQL
#   → matching Book or None comes back

from sqlmodel import Session,select
from app.books.models import Book

def get_book_by_id(session:Session,book_id:int)->Book | None:
    return session.get(Book,book_id)

def get_book_by_isbn(session: Session, isbn: str) -> Book | None:
    statement = select(Book).where(Book.isbn == isbn)
    return session.exec(statement).first()

def get_books(session:Session,offset:int=0,limit:int =100)-> list[Book]:
    statement=select(Book).offset(offset).limit(limit)
    return list(session.exec(statement).all())

def add_book(session:Session,book: Book)->Book:
    session.add(book)
    return book
#add_book only adds the object to the session; the service will commit it to PostgreSQL.