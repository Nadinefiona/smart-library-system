from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Tuple

from .utils import permission_check, track_access


class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        if pages <= 0:
            raise ValueError("Pages must be a positive integer.")
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self) -> str:
        return f"{self.title} by {self.author}"

    def __len__(self) -> int:
        return self.pages

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented
        return (self.title, self.author) == (other.title, other.author)


class Library:
    def __init__(self, name: str) -> None:
        self.name = name
        self._books: List[Book] = []
        self._borrowed: Dict[Tuple[str, str], str] = {}

    def __repr__(self) -> str:
        return f"Library(name={self.name!r}, books={len(self)})"

    def __len__(self) -> int:
        return len(self._books)

    def __getitem__(self, index: int) -> Book:
        return self._books[index]

    @property
    def available_books(self) -> Iterable[Book]:
        return (
            book
            for book in self._books
            if (book.title, book.author) not in self._borrowed
        )

    @permission_check("Admin")
    def add_book(self, user, book: Book) -> None:
        self._books.append(book)

    @permission_check("Admin")
    def remove_book(self, user, book: Book) -> None:
        try:
            self._books.remove(book)
        except ValueError as exc:
            raise ValueError("Book not found in library.") from exc
        self._borrowed.pop(book, None)

    @track_access
    def borrow_book(self, borrower: str, book: Book) -> None:
        if book not in self._books:
            raise ValueError("Book is not part of this library.")
        key = (book.title, book.author)
        if key in self._borrowed:
            raise ValueError("Book is already borrowed.")
        self._borrowed[key] = borrower

    @track_access
    def return_book(self, borrower: str, book: Book) -> None:
        key = (book.title, book.author)
        current_borrower: Optional[str] = self._borrowed.get(key)
        if current_borrower is None:
            raise ValueError("Book was not borrowed from this library.")
        if current_borrower != borrower:
            raise ValueError("This borrower did not borrow the book.")
        del self._borrowed[key]

    def find_by_title(self, title: str) -> List[Book]:
        lowered = title.lower()
        return [book for book in self._books if book.title.lower() == lowered]

    def find_by_author(self, author: str) -> List[Book]:
        lowered = author.lower()
        return [book for book in self._books if book.author.lower() == lowered]

