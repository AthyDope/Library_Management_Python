import os

# File to store the library books
BOOKS_FILE = "books.txt"

def load_books():
    """Load books from the books file."""
    if not os.path.exists(BOOKS_FILE):
        return []
    
    with open(BOOKS_FILE, "r") as file:
        books = [line.strip().split("|") for line in file]
    return books

def save_books(books):
    """Save books to the books file."""
    with open(BOOKS_FILE, "w") as file:
        for book in books:
            file.write("|".join(book) + "\n")

def add_book(books):
    """Add a new book to the library."""
    title = input("Enter book title: ").strip()
    author = input("Enter book author: ").strip()
    status = "Available"
    books.append([title, author, status])
    print(f"Book '{title}' by {author} added.")

def view_books(books):
    """View all books in the library."""
    if not books:
        print("No books available.")
    else:
        print("\nLibrary Books:")
        for idx, (title, author, status) in enumerate(books, 1):
            print(f"{idx}. {title} by {author} - {status}")

def borrow_book(books):
    """Borrow a book from the library."""
    view_books(books)
    if not books:
        return

    book_num = int(input("Enter the book number to borrow: ")) - 1
    if 0 <= book_num < len(books):
        if books[book_num][2] == "Available":
            books[book_num][2] = "Borrowed"
            print(f"You have borrowed '{books[book_num][0]}'.")
        else:
            print("The book is already borrowed.")
    else:
        print("Invalid book number.")

def return_book(books):
    """Return a borrowed book to the library."""
    view_books(books)
    if not books:
        return

    book_num = int(input("Enter the book number to return: ")) - 1
    if 0 <= book_num < len(books):
        if books[book_num][2] == "Borrowed":
            books[book_num][2] = "Available"
            print(f"You have returned '{books[book_num][0]}'.")
        else:
            print("The book was not borrowed.")
    else:
        print("Invalid book number.")

def delete_book(books):
    """Delete a book from the library."""
    view_books(books)
    if not books:
        return

    book_num = int(input("Enter the book number to delete: ")) - 1
    if 0 <= book_num < len(books):
        book = books.pop(book_num)
        print(f"Book '{book[0]}' by {book[1]} deleted.")
    else:
        print("Invalid book number.")

def main():
    books = load_books()
    while True:
        print("\nLibrary Management System")
        print("1. Add a Book")
        print("2. View Books")
        print("3. Borrow a Book")
        print("4. Return a Book")
        print("5. Delete a Book")
        print("6. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_book(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            borrow_book(books)
        elif choice == "4":
            return_book(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            save_books(books)
            print("Books saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
