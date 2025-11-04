class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        """Borrows a book if available."""
        if book.available_copies > 0:
            book.update_copies(-1)  # Decrease available copies
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed {book.title}")
        else:
            print(f"{book.title} is currently unavailable.")

    def return_book(self, book):
        """Returns a borrowed book."""
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.update_copies(1)  # Increase available copies
            print(f"{self.name} returned {book.title}")

    def display_member_info(self):
        """Displays information about the member and their borrowed books."""
        print(f"Member ID: {self.member_id}, Name: {self.name}")
        print("Borrowed Books:")
        for book in self.borrowed_books:
            print(f"- {book.title}")
