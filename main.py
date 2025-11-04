from classes.library import Library
from classes.book import Book
from classes.member import Member


# Function to display the menu
def display_menu():
    print("\nMenu:")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Display All Books")
    print("6. Display All Members")
    print("7. Exit")

# Function to load books from the file
def load_books():
    books = []
    try:
        with open('books.txt', 'r') as file:
            for line in file:
                book_id, title, author, available_copies = line.strip().split(',')
                books.append(Book(book_id, title, author, int(available_copies)))
    except FileNotFoundError:
        print("Books file not found. Starting fresh.")
    return books

# Function to load members from the file
def load_members():
    members = []
    try:
        with open('members.txt', 'r') as file:
            for line in file:
                member_id, name = line.strip().split(',')
                members.append(Member(member_id, name))
    except FileNotFoundError:
        print("Members file not found. Starting fresh.")
    return members

# Function to save books to the file
def save_books(books):
    with open('books.txt', 'w') as file:
        for book in books:
            file.write(f"{book.book_id},{book.title},{book.author},{book.available_copies}\n")

# Function to save members to the file
def save_members(members):
    with open('members.txt', 'w') as file:
        for member in members:
            file.write(f"{member.member_id},{member.name}\n")

# Main function to run the program
def main():
    # Create Library instance
    library = Library()
    
    # Load data from files (books and members)
    library.books = load_books()
    library.members = load_members()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            # Add a new book
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author: ")
            available_copies = int(input("Enter Available Copies: "))
            book = Book(book_id, title, author, available_copies)
            library.add_book(book)
        elif choice == "2":
            # Add a new member
            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")
            member = Member(member_id, name)
            library.add_member(member)
        elif choice == "3":
            # Borrow a book
            member_id = input("Enter Member ID: ")
            book_title = input("Enter Book Title to Borrow: ")
            library.borrow_transaction(member_id, book_title)
        elif choice == "4":
            # Return a book
            member_id = input("Enter Member ID: ")
            book_title = input("Enter Book Title to Return: ")
            library.return_transaction(member_id, book_title)
        elif choice == "5":
            # Display all books
            library.display_all_books()
        elif choice == "6":
            # Display all members
            library.display_all_members()
        elif choice == "7":
            # Save books and members to files before exiting
            save_books(library.books)
            save_members(library.members)
            print("Exiting the program.")
            break
        else:
            print("Invalid choice, please try again.")

# Run the main program
if __name__ == '__main__':
    main()
