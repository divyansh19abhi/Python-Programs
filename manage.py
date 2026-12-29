class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added")

    def display(self):
        print("Available books:", self.books)

    def search(self, book):
        if book in self.books:
            print("Book found")
        else:
            print("Book not found")

    def issue(self, book):
        if book in self.books:
            self.books.remove(book)
            print("Book issued")
        else:
            print("Book unavailable")

    def return_book(self, book):
        self.books.append(book)
        print("Book returned")


lib = Library()

lib.add_book("Python")
lib.add_book("C++")

lib.display()
lib.search("Python")
lib.issue("Python")
lib.display()
lib.return_book("Python")
lib.display()