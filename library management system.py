#1.library management system
class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)
        self.books.append(book)
        print("Book added successfully!")

    def show_books(self):
        if not self.books:
            print("No books in library")
        else:
            print("\nLibrary Books:")
            for book in self.books:
                status = "Available" if book.available else "Borrowed"
                print(book.book_id, book.title, book.author, status)

    def search_book(self):
        title = input("Enter book title to search: ")

        for book in self.books:
            if book.title.lower() == title.lower():
                print("Book Found:", book.title, "by", book.author)
                return

        print("Book not found")

    def borrow_book(self):
        book_id = int(input("Enter Book ID to borrow: "))

        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    print("Book borrowed successfully!")
                else:
                    print("Book already borrowed")
                return

        print("Book not found")

    def return_book(self):
        book_id = int(input("Enter Book ID to return: "))

        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    print("Book returned successfully!")
                else:
                    print("Book was not borrowed")
                return

        print("Book not found")


library = Library()

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        library.add_book()

    elif choice == 2:
        library.show_books()

    elif choice == 3:
        library.search_book()

    elif choice == 4:
        library.borrow_book()

    elif choice == 5:
        library.return_book()

    elif choice == 6:
        print("Thank you!")
        break

    else:
        print("Invalid choice")