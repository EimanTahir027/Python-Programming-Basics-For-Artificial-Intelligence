"""Mini project: manage the borrowing status of library books."""


class LibraryBook:
    """Represent one book and whether it is currently borrowed."""

    def __init__(self, title: str, author: str) -> None:
        if not title.strip() or not author.strip():
            raise ValueError("Book title and author are required.")

        self.title = title
        self.author = author
        self._is_borrowed = False

    @property
    def is_borrowed(self) -> bool:
        return self._is_borrowed

    def borrow(self) -> None:
        if self._is_borrowed:
            raise ValueError(f'"{self.title}" is already borrowed.')
        self._is_borrowed = True

    def return_book(self) -> None:
        if not self._is_borrowed:
            raise ValueError(f'"{self.title}" has not been borrowed.')
        self._is_borrowed = False

    def display_status(self) -> None:
        status = "Borrowed" if self.is_borrowed else "Available"
        print(f"{self.title} by {self.author} — {status}")


def main() -> None:
    books = [
        LibraryBook("Python Crash Course", "Eric Matthes"),
        LibraryBook("Automate the Boring Stuff with Python", "Al Sweigart"),
    ]

    print("Initial library status:")
    for book in books:
        book.display_status()

    print("\nBorrowing the first book...")
    books[0].borrow()
    books[0].display_status()

    print("\nReturning the first book...")
    books[0].return_book()
    books[0].display_status()


if __name__ == "__main__":
    main()
