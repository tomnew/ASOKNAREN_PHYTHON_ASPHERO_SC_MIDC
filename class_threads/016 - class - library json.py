import json  # Importing JSON for file handling



# Book Class

class Book:



    def __init__(self, title, author):

        self.title = title

        self.author = author



    def to_dict(self):

        return {"title": self.title, "author": self.author}



# Library Class

class Library:



    def __init__(self, filename="library.json"):

        self.filename = filename

        self.books = self.load_books()  # Load books from file on startup



    def load_books(self):

        try:

            with open(self.filename, "r") as file:

                return json.load(file)  # Load and return the book list

        except (FileNotFoundError, json.JSONDecodeError):

            return []  # Return an empty list if file is missing or corrupt



    def save_books(self):

        with open(self.filename, "w") as file:

            json.dump(self.books, file, indent=4)  # Save books in readable format



    def add_book(self, title, author):

        book = Book(title, author)  # Create a Book object

        self.books.append(book.to_dict())  # Convert to dictionary and store it

        self.save_books()  # Save updated book list

        print(f"Book '{title}' added successfully!")



    def display_books(self):

        if not self.books:  # Check if the book list is empty

            print("No books available in the library.")

            return

        print("\nLibrary Books:")

        for index, book in enumerate(self.books, start=1):

            print(f"{index}. {book['title']} by {book['author']}")



    def remove_book(self, title):

        for book in self.books:

            if book['title'].lower() == title.lower():  # Case-insensitive search

                self.books.remove(book)  

                self.save_books()  # Save updated book list to file

                print(f"Book '{title}' removed successfully!")

                return

        print("Book not found!")  # If the book is not found



# Create a Library object

library = Library()



# Run the program

while True:

    print("\nLibrary Management System")

    print("1. Add Book")       # Option to add a new book

    print("2. Display Books")  # Option to show all books

    print("3. Remove Book")    # Option to remove a book

    print("4. Exit")           # Option to exit the program



    choice = input("Enter your choice: ")  



    # Choices

    if choice == "1":

        title = input("Enter book title: ")  

        author = input("Enter author name: ")  

        library.add_book(title, author)  

    

    elif choice == "2":

        library.display_books()  

    

    elif choice == "3":

        title = input("Enter the title of the book to remove: ")  

        library.remove_book(title)  



    elif choice == "4":

        print("Exiting the program.")  

        break  



    else:

        print("Invalid choice, please try again.")  

