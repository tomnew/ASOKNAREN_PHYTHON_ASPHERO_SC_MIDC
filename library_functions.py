#create a library  managment system with functions to add, remove, and search for books in the library. 
# Each book should have a title, author, and publication year.
# add customers to the library system with functions to add, remove, and search for customers. Each customer should have a name, email, and a list of borrowed books.

customers = []
library_books = []

def add_book(library, title, author, publication_year=2026):
    book = { 'title': title,
            'author': author,
            'publication_year': publication_year}
    library.append(book)

    print(f"book: {title} by {author} ({publication_year}) successfully added to the library")

def remove_book(library, title):
    for book in library:
        if book['title'] == title:
            library.remove(book)
    print(f"Removed book: {title}")

def search_book(library, title):
    print(f"Searching for book: {title}")

def add_customer(customers, name, email):
    print(f"Adding customer: {name} with email {email}")

def remove_customer(customers, name):
    print(f"Removing customer: {name}")

def search_customer(customers, name):
    print(f"Searching for customer: {name}")


def list_books(library):
    print("Books in the library:")
    for book in library:
        print(f"{book['title']} by {book['author']} ({book['publication_year']})")

print("welcome to the library management system")

while True:
    operation = input("Enter operation (add_book, remove_book, search_book, add_customer, remove_customer, search_customer): ").strip().lower()

    if operation == "add_book":
        title = input("Enter book title: ")
        author = input("Enter book author: ")

        try:
             publication_year = int(input("Enter publication year: "))
        except ValueError:
            print("Invalid input for publication year. Setting it to default value of 2026.")
            publication_year = 2026
        except Exception as e:
            print(f"An error occurred: {e}")
            publication_year = 2026
            
        if publication_year > 0:
            add_book(library_books, title, author)
        else:
            add_book(library_books, title, author, publication_year)
        

    elif operation == "remove_book":
        title = input("Enter book title to remove: ")
        remove_book(library_books, title)

    elif operation == "list_books":
        list_books(library_books)

    elif operation == "done":
        print("Exiting the library management system. Goodbye!")
        break