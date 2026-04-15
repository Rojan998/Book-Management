from pydantic import BaseModel, Field
from typing import Optional


class Book(BaseModel):
    id: int
    title: str
    author: str
    genre: str
    year: int


class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_lenght=1, max_length=100)
    genre: str = Field(..., min_lenght=1, max_length=100)
    year: int = Field(..., ge=0, le=2100)


class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    author: Optional[str] = Field(None, min_length=1, max_length=100)
    genre: Optional[str] = Field(None, min_length=1, max_length=100)
    year: Optional[str] = Field(None, ge=0, le=2100)
