from __future__ import annotations

from dataclasses import dataclass

from . import Book, Library, borrow_item


@dataclass
class User:
    name: str
    role: str


def main() -> None:
    user_1 = User(name="User 1", role="Admin")
    user_2 = User(name="User 2", role="Member")

    library = Library(name="My Library")

    book_1 = Book(title="Book 1", author="Author 1", pages=320)
    book_2 = Book(title="Book 2", author="Author 2", pages=410)

    library.add_book(user_1, book_1)
    library.add_book(user_1, book_2)

    try:
        library.add_book(
            user_2,
            Book(title="Book 3", author="Author 3", pages=260),
        )
    except PermissionError as exc:
        print(f"Permission check blocked non-admin add_book: {exc}")

    print(f"\nLibrary '{library.name}' currently holds {len(library)} books:")
    for book in library:
        print(f" - {book}")

    print("\nBorrowing and returning a book:")
    library.borrow_book(user_2.name, book_1)
    library.return_book(user_2.name, book_1)

    class Magazine:
        def __init__(self, title: str) -> None:
            self.title = title

    magazine = Magazine(title="Magazine 1")
    duck_typed_message = borrow_item(magazine)
    print(f"\nDuck typing demo: {duck_typed_message}")


if __name__ == "__main__":
    main()

