class Library:
    def __init__(self):
        self.books = []  # List of all books
        self.issued_books = {}  # Dictionary: student → book
        self.load_books()
        self.load_issued_books()

    def add_book(self, book):
        self.books.append(book)
        self.save_books()
        print(f"Book '{book}' added to library.")

    def display_books(self):
        print("\nAvailable Books:")
        available = [book for book in self.books if book not in self.issued_books.values()]
        if available:
            for book in available:
                print("-", book)
        else:
            print("No books available.")

    def issue_book(self, student, book):
        if book not in self.books:
            print("❌ Book not found in library.")
        elif book in self.issued_books.values():
            print("❌ Book already issued.")
        else:
            self.issued_books[student] = book
            self.save_issued_books()
            print(f"✅ Book '{book}' issued to {student}.")

    def return_book(self, student):
        if student in self.issued_books:
            book = self.issued_books.pop(student)
            self.save_issued_books()
            print(f"✅ {student} returned '{book}'.")
        else:
            print("❌ No book issued to this student.")

    def save_books(self):
        try:
            with open("books.txt", "w") as f:
                for book in self.books:
                    f.write(book + "\n")
        except Exception as e:
            print("Error saving books:", e)

    def load_books(self):
        try:
            with open("books.txt", "r") as f:
                for line in f:
                    book = line.strip()
                    if book:
                        self.books.append(book)
        except FileNotFoundError:
            pass  # No books yet

    def save_issued_books(self):
        try:
            with open("issued.txt", "w") as f:
                for student, book in self.issued_books.items():
                    f.write(f"{student}:{book}\n")
        except Exception as e:
            print("Error saving issued books:", e)

    def load_issued_books(self):
        try:
            with open("issued.txt", "r") as f:
                for line in f:
                    line = line.strip()
                    if ":" in line:
                        student, book = line.split(":", 1)
                        self.issued_books[student] = book
        except FileNotFoundError:
            pass


# Main Program
lib = Library()

while True:
    print("\n📘 Library Menu")
    print("1. Add Book")
    print("2. Display Available Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name to add: ")
        lib.add_book(book)

    elif choice == "2":
        lib.display_books()

    elif choice == "3":
        student = input("Enter student name: ")
        book = input("Enter book name to issue: ")
        lib.issue_book(student, book)

    elif choice == "4":
        student = input("Enter student name to return book: ")
        lib.return_book(student)

    elif choice == "5":
        print("Exiting Library System...")
        break

    else:
        print("Invalid choice. Please try again.")