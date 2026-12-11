print("Library mangement system")
class Library:
    def __init__(self):
        self.books = {
            "Dopamine detox": {"author": "Thibaut Meurisse", "Book ID": "9788525995179", "availability": True},
            "Think like a monk": {"author": "Jay Shetty", "Book ID": "9781982134488", "availability": True},
            "Animal farm": {"author": "George Orwell", "Book ID": "9780452284241", "availability": True},
            "Rich dad poor dad": {"author": "Robert T. Kiyosaki", "Book ID": "9781612680699", "availability": True}
        }
    def add_book(self, title, author, Book_ID):
        self.books[title] = {
        "author": author,
        "Book ID": Book_ID,
        "availability": True
        }
        print(f"'{title}' has successfully added to the library")
    def borrow_book(self, title):
        if title in self.books:
            if self.books[title]["availability"]:
                self.books[title]["availability"] = False
                print(f"You've borrowed '{title}'. Enjoy reading!")
            else:
                print(f"Sorry, '{title}' is already borrowed.")
        else:
            print(f"'{title}' does not exist in the library.")
    def return_book(self, title):
        if title in self.books:
            if self.books[title]["availability"] == False:
                self.books[title]["availability"] = True
                print(f"You have returned '{title}'. Thank you.")
            else:
                print(f"{title} is already available.")
        else:
            print(f"'{title}' does not exist in the library.")
    def book_info(self, title):
        if title in self.books:
            books = self.books[title]
            print(f"Book Information for '{title}':")
            print(f"Author: {books["author"]}")
            print(f"Book ID: {books["Book ID"]}")
            print(f"Availability: {'Available' if books["availability"] else 'Not Available'}")
        else:
            print(f"'{title}' does not exist in the library.")
lib = Library()
lib.book_info("Think like a monk")
print()
lib.add_book("My book", "Fahad", "2154")
print()
print()
lib.book_info("My book")
print()
lib.borrow_book("My book")
print()
lib.borrow_book("Think like a monk")
print()
lib.book_info("Think like a monk")
print()
lib.return_book("Think like a monk")
print()
lib.book_info("Think like a monk")
print()
lib.book_info("My book")
print()
lib.return_book("Animal farm")
print()
lib.return_book("My book")
print()
lib.book_info("My book")
print()
lib.return_book("My book")
print()
lib.book_info("My book")