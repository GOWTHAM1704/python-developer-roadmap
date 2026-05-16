class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_checked_out = False

    def __str__(self):
        status = "Checked Out" if self.is_checked_out else "Available"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) - [{status}]"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"✅ Added: {book.title}")

    def show_books(self):
        if not self.books:
            print("The library is currently empty.")
        else:
            print("\n--- Library Catalog ---")
            for book in self.books:
                print(book)

    def check_out(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if not book.is_checked_out:
                    book.is_checked_out = True
                    print(f"📖 You checked out '{book.title}'.")
                    return
                else:
                    print(f"⚠️ '{book.title}' is already checked out.")
                    return
        print("❌ Book not found.")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                book.is_checked_out = False
                print(f"📚 You returned '{book.title}'.")
                return
        print("❌ Book not found.")

def main():
    my_library = Library()
    
    # Adding some starter books
    my_library.add_book(Book("1984", "George Orwell", "12345"))
    my_library.add_book(Book("The Hobbit", "J.R.R. Tolkien", "67890"))
    my_library.add_book(Book("Clean Code", "Robert C. Martin", "11223"))

    while True:
        print("\n--- 🏛️ Library Menu ---")
        print("1. View Books")
        print("2. Add New Book")
        print("3. Check Out Book (by ISBN)")
        print("4. Return Book (by ISBN)")
        print("5. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            my_library.show_books()
        elif choice == '2':
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            isbn = input("Enter ISBN: ")
            my_library.add_book(Book(title, author, isbn))
        elif choice == '3':
            isbn = input("Enter ISBN to check out: ")
            my_library.check_out(isbn)
        elif choice == '4':
            isbn = input("Enter ISBN to return: ")
            my_library.return_book(isbn)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
