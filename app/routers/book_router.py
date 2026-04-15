from fastapi import APIRouter, HTTPException, Query, status

from app.models.book import Book, BookCreate, BookUpdate
from app.repositories.book_repository import BookRepository
from app.services.book_service import BookService

router = APIRouter(prefix="/books", tags=["Books"])

repository = BookRepository("data/books.csv")
service = BookService(repository)


@router.get("", response_model=list[Book])
def get_books(
    author: str | None = Query(default=None),
    genre: str | None = Query(default=None),
    year: int | None = Query(default=None),
    search: str | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
):
    return service.list_books(
        author=author,
        genre=genre,
        year=year,
        search=search,
        page=page,
        size=size,
    )


@router.get("/{book_id}", response_model=Book)
def get_book(book_id: int):
    book = service.get_book(book_id)
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )
    return book


@router.post("", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(payload: BookCreate):
    return service.create_book(payload)


@router.put("/{book_id}", response_model=Book)
def update_book(book_id: int, payload: BookUpdate):
    updated_book = service.update_book(book_id, payload)
    if not updated_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )
    return updated_book


@router.delete("/{book_id}")
def delete_book(book_id: int):
    deleted = service.delete_book(book_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )
    return {"message": "Book deleted successfully"}
