"""A small library that tracks who borrowed which book."""

from dataclasses import dataclass, field
from enum import Enum


class Status(Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"


class LoanError(Exception):
    """Raised when a book cannot be lent or returned."""


@dataclass
class Book:
    title: str
    author: str
    borrower: str | None = None

    @property
    def status(self) -> Status:
        if self.borrower is None:
            return Status.AVAILABLE

        return Status.BORROWED


@dataclass
class Library:
    books: dict[str, Book] = field(default_factory=dict)

    @classmethod
    def with_books(cls, *books: Book) -> "Library":
        return cls({book.title: book for book in books})

    def lend(self, title: str, reader: str) -> Book:
        """Lend a book to a reader, if nobody else has it."""
        book = self._find(title)
        if book.status is Status.BORROWED:
            raise LoanError(f"{title} is already borrowed")

        book.borrower = reader
        return book

    def give_back(self, title: str) -> None:
        """Put a borrowed book back on the shelf."""
        book = self._find(title)
        if book.status is Status.AVAILABLE:
            raise LoanError(f"{title} was never borrowed")

        book.borrower = None

    def available(self) -> list[Book]:
        # Only the books that are on the shelf right now
        return [
            book
            for book in self.books.values()
            if book.status is Status.AVAILABLE
        ]

    def _find(self, title: str) -> Book:
        try:
            return self.books[title]
        except KeyError:
            raise LoanError(f"Unknown book: {title}") from None
