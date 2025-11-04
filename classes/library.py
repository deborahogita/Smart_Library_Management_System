class Library:
    def __init__(self):
        self.books = []  # List of books in the library
        self.members = []  # List of members in the library

    def add_book(self, book):
        """Adds a book to the library."""
        self.books.append(book)

    def add_member(self, member):
        """Adds a member to the library."""
        self.members.append(member)

    def display_all_books(self):
        """Displays all books in the library."""
        print("All Books:")
        for book in self.books:
            book.display_info()

    def display_all_members(self):
        """Displays all members in the library."""
        print("All Members:")
        for member in self.members:
            member.display_member_info()

    def borrow_transaction(self, member_id, book_title):
        """Handles a borrow transaction."""
        member = self.find_member(member_id)
        book = self.find_book(book_title)
        if member and book:
            member.borrow_book(book)

    def return_transaction(self, member_id, book_title):
        """Handles a return transaction."""
        member = self.find_member(member_id)
        book = self.find_book(book_title)
        if member and book:
            member.return_book(book)

    def find_book(self, title):
        """Finds a book by its title."""
        for book in self.books:
            if book.title == title:
                return book
        print("Book not found.")
        return None

    def find_member(self, member_id):
        """Finds a member by their ID."""
        for member in self.members:
            if member.member_id == member_id:
                return member
        print("Member not found.")
        return None
