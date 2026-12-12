# Defines the Book database table

from sqlmodel import Field, SQLModel

class Book(SQLModel, table=True):
    __tablename__ = "books"
    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(min_length=1, max_length=255)
    author: str = Field(min_length=1, max_length=255)
    category: str = Field(min_length=1, max_length=100)
    isbn: str = Field(min_length=10, max_length=20, unique=True)
    status: str = Field(default="available", max_length=20)
    image_url: str | None = Field(default=None, max_length=2048)