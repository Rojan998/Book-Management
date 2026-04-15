from typing import List, Optional
from app.models.book import Book, BookCreate, BookUpdate
from app.repositories.book_repository import BookRepository


class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def list_books(
        self,
        author: Optional[str] = None,
        genre: Optional[str] = None,
        year: Optional[int] = None,
        search: Optional[str] = None,
        page: int = 1,
        size: int = 10,
    ) -> List[Book]:
        books = self.repository.get_all()

        if author:
            books = [book for book in books if book.author.lower() == author.lower()]
        if genre:
            books = [book for book in books if book.genre.lower() == genre.lower()]
        if year:
            books = [book for book in books if book.year == year]

        if search:
            search_lower = search.lower()
            books = [
                book
                for book in books
                if search_lower in book.title.lower()
                or search_lower in book.author.lower()
                or search_lower in book.genre.lower()
            ]
        start = (page - 1) * size
        end = start + size
        return books[start:end]

    def get_book(self, book_id: int) -> Optional[Book]:
        return self.repository.get_by_id(book_id)

    def create_book(self, payload: BookCreate) -> Book:
        books = self.repository.get_all()
        next_id = max((book.id for book in books), default=0) + 1

        new_book = Book(
            id=next_id,
            title=payload.title,
            author=payload.author,
            genre=payload.genre,
            year=payload.year,
        )

        return self.repository.create(new_book)

    def update_book(self, book_id: int, payload: BookUpdate) -> Optional[Book]:
        existing_book = self.repository.get_by_id(book_id)
        if not existing_book:
            return None

        updated_data = existing_book.model_dump()

        for key, value in payload.model_dump(exclude_unset=True).items():
            updated_data[key] = value

        updated_book = Book(**updated_data)
        return self.repository.update(updated_book)

    def delete_book(self, book_id: int) -> bool:
        return self.repository.delete(book_id)
