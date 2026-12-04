# Defines BookCreate and BookResponse validation

from pydantic import Basemodel,ConfigDict,Field

class BookCreate(Basemodel):
    title:str=Field(min_length=1,max_lenght=255)
    author: str = Field(min_length=1, max_length=255)
    category: str = Field(min_length=1, max_length=100)
    isbn: str = Field(min_length=10, max_length=20)
    image_url: str | None = Field(default=None, max_length=2048)

class BookResponse(Basemodel):
    model_config=ConfigDict(from_attributes=True)
    id:int
    title: str
    author: str
    category: str
    isbn: str
    status: str
    image_url: str | None = None