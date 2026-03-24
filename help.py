Instructions
Save the Script: Save the above code as library_management_system.py.
Run the Script: Open your terminal or command prompt, navigate to the directory where the script is saved, and run it with python library_management_system.py.
Features
Load and Save Books: Loads books from and saves books to a books.txt file, allowing persistence across sessions.
Add a Book: Adds a new book to the library.
View Books: Displays all books in the library.
Borrow a Book: Marks a book as borrowed.
Return a Book: Marks a borrowed book as returned.
Delete a Book: Deletes a book from the library.
Exit: Saves the book data and exits the program
load_books Function:

Loads books from a text file and returns a list of books.
Each book is represented as a list [title, author, status].
save_books Function:

Saves the list of books to a text file.
add_book Function:

Adds a new book to the list.
view_books Function:

Displays all books in the list with their status.
borrow_book Function:

Marks a book as borrowed if it is available.
return_book Function:

Marks a book as available if it is borrowed.
delete_book Function:

Deletes a book from the list.
main Function:

Manages user interaction and calls the relevant functions based on user input.
This script provides a simple and effective way to manage a small library of books on a local device. You can expand it by adding features like search, categories, or user management.





