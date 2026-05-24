# Library Management System

A simple command-line Library Management System written in Python.

## Project File

- `library_functions.py` - main program for managing books (and starter customer functions).

## Current Features

- Add a book (title, author, publication year)
- Remove a book by title
- List all books in the library
- Basic input handling for publication year
- Starter customer functions included (`add_customer`, `remove_customer`, `search_customer`)

## Requirements

- Python 3.8+

## How to Run

1. Open terminal in the project folder.
2. Run:

```bash
python3 library_functions.py
```

## Available Commands in Program

Type one of these operations when prompted:

- `add_book`
- `remove_book`
- `list_books`
- `done`

## Example Flow

```text
Enter operation (add_book, remove_book, search_book, add_customer, remove_customer, search_customer): add_book
Enter book title: Atomic Habits
Enter book author: James Clear
Enter publication year: 2018
```

## Notes

- Data is currently stored in memory and resets when the program exits.
- Some operations shown in the prompt are placeholders and can be enhanced.

## Suggested Enhancements

- Add file persistence (JSON/CSV)
- Fully implement customer add/remove/search logic
- Implement book search logic
- Add borrow/return book workflow
- Add unit tests for core functions

## Author

Created for class practice and learning Python functions and file management.
