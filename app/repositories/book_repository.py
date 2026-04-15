import csv
from pathlib import Path
from typing import Optional, List

from app.models.book import Book


class BookRepository:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self.file_path.exists():
            with self.file_path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file, fieldnames=["id", "title", "author", "genre", "year"]
                )
                writer.writeheader()

    def get_all(self) -> List[Book]:
        books = []

        with self.file_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                books.append(
                    Book(
                        id=int(row["id"]),
                        title=row["title"],
                        author=row["author"],
                        genre=row["genre"],
                        year=row["year"],
                    )
                )
        return books

    def get_by_id(self, book_id: int) -> Optional[Book]:
        books = self.get_all()
        for book in books:
            if book.id == book_id:
                return book
        return None

    def save_all(self, books: List[Book]) -> None:
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(
                file, fieldnames=["id", "title", "author", "genre", "year"]
            )
            writer.writeheader()
            for book in books:
                writer.writerow(book.model_dump())

    def create(self, book: Book) -> Book:
        books = self.get_all()
        books.append(book)
        self.save_all(books)
        return book

    def update(self, updated_book: Book) -> Optional[Book]:
        books = self.get_all()

        for index, book in enumerate(books):
            if book.id == updated_book.id:
                books[index] = updated_book
                self.save_all(books)
                return updated_book
        return None

    def delete(self, book_id: int) -> bool:
        books = self.get_all()
        filtered_books = [book for book in books if book.id != book_id]

        if len(filtered_books) == len(books):
            return False
        self.save_all(filtered_books)
        return True
