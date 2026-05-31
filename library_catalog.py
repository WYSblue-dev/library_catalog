"""
Exercise: Library Catalog
Module 2 — Advanced Python & Data Handling

Objective: Build three classes — Book, EBook, and Catalog —
using OOP principles: encapsulation, inheritance, and method overriding.
"""

# ============================================================
# Book — base class
# ============================================================


class Book:
    """Represents a physical book in the library.

    Physical books can only be checked out by one person at a time,
    so checked_out is a boolean.
    """

    def __init__(self, title, author, year):
        """Initialize a Book.

        Args:
            title: Book title string
            author: Author name string
            year: Publication year, must be a positive integer
        """
        if not isinstance(year, int) or year <= 0:
            raise ValueError("year must be a positive integer")

        self.title = str(title)
        self.author = str(author)
        self.year = year
        self.checked_out = False

    def check_out(self):
        """Mark the book as checked out."""
        if self.checked_out:
            raise ValueError("Book is already checked out.")

        self.checked_out = True

    def return_book(self):
        """Return the book to the shelf."""
        if not self.checked_out:
            raise ValueError("Book was not checked out.")

        self.checked_out = False

    def __repr__(self):
        """Return a readable representation of the book."""
        status = "OUT" if self.checked_out else "available"
        return f"Book({self.title!r}, {self.author!r}, {self.year}) [{status}]"


# ============================================================
# EBook — subclass of Book
# ============================================================


class EBook(Book):
    """Represents an electronic book.

    EBooks can be checked out by multiple people at once,
    so this class uses _checkout_count instead of a simple boolean.
    """

    def __init__(self, title, author, year, file_size_mb):
        """Initialize an EBook."""
        self._checkout_count = 0

        super().__init__(title, author, year)

        self.file_size_mb = float(file_size_mb)

    @property
    def checked_out(self):
        """Return True if at least one user has this EBook checked out."""
        return self._checkout_count > 0

    @checked_out.setter
    def checked_out(self, value):
        """Keep EBook compatible with Book's checked_out interface."""
        if value is False:
            self._checkout_count = 0
        elif value is True:
            self._checkout_count = max(1, self._checkout_count)
        else:
            raise ValueError("checked_out must be True or False")

    def check_out(self):
        """Increment the checkout counter."""
        self._checkout_count += 1

    def return_book(self):
        """Decrement the checkout counter."""
        if self._checkout_count == 0:
            raise ValueError("EBook was not checked out.")

        self._checkout_count -= 1

    def __repr__(self):
        """Return a readable representation of the ebook."""
        return (
            f"EBook({self.title!r}, {self.author!r}, {self.year}, "
            f"{self.file_size_mb:.1f} MB) "
            f"[{self._checkout_count} active checkout(s)]"
        )


# ============================================================
# Catalog — container and search layer
# ============================================================


class Catalog:
    """Holds a collection of Book and EBook objects."""

    def __init__(self):
        self.books = []

    def add_book(self, book):
        """Add a Book or EBook to the catalog."""
        self.books.append(book)

    def search_by_author(self, author):
        """Return all books whose author contains the search string."""
        author = author.lower()
        return [book for book in self.books if author in book.author.lower()]

    def search_by_title(self, keyword):
        """Return all books whose title contains the keyword."""
        keyword = keyword.lower()
        return [book for book in self.books if keyword in book.title.lower()]

    def get_available(self):
        """Return all books that are not currently checked out."""
        return [book for book in self.books if not book.checked_out]

    def summary(self):
        """Print a summary of the catalog."""
        total_books = len(self.books)
        available_books = len(self.get_available())
        checked_out_books = total_books - available_books
        ebook_count = sum(isinstance(book, EBook) for book in self.books)

        print("=" * 40)
        print("Summary")
        print("=" * 40)
        print(f"Total books : {total_books}")
        print(f"Available   : {available_books}")
        print(f"Checked out : {checked_out_books}")
        print(f"EBooks      : {ebook_count}")


# ============================================================
# Tests
# ============================================================


if __name__ == "__main__":
    catalog = Catalog()
    catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
    catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
    catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

    # Search
    results = catalog.search_by_title("python")
    print(results)

    # Check out physical book
    catalog.books[0].check_out()
    available = catalog.get_available()
    print(f"Available: {len(available)} books")

    catalog.summary()

    # EBook multi-checkout demo
    print("\nEBook multi-checkout demo:")
    ebook = catalog.books[2]
    ebook.check_out()
    ebook.check_out()
    print(f"After 2 checkouts: {ebook}")

    ebook.return_book()
    print(f"After 1 return   : {ebook}")
