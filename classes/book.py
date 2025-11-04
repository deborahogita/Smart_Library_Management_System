class Book:
    def __init__(self, book_id, title, author, available_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available_copies = available_copies

    def display_info(self):
        """Displays information about the book."""
        print(f"Book ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Available Copies: {self.available_copies}")

    def update_copies(self, number):
        """Updates the number of available copies of the book (increase or decrease)."""
        self.available_copies += number
        if self.available_copies < 0:
            self.available_copies = 0
