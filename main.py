from datetime import datetime, timedelta


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False


class User:
    def __init__(self, name):
        self.name = name
        self.books = []


class Library:
    def __init__(self):
        self.books = []
        self.users = {}

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users[user.name] = user

    def borrow(self, username, book_title):
        user = self.users.get(username)
        for book in self.books:
            if book.title == book_title and not book.is_borrowed:
                book.is_borrowed = True
                user.books.append({
                    "book": book.title,
                    "date": datetime.now(),
                    "due": datetime.now() + timedelta(days=7)
                })
                return "Borrowed"
        return "Not available"

    def return_book(self, username, book_title):
        user = self.users.get(username)
        for b in user.books:
            if b["book"] == book_title:
                user.books.remove(b)
                return "Returned"


lib = Library()
lib.add_book(Book("Python", "Guido"))
lib.add_user(User("Ali"))

print(lib.borrow("Ali", "Python"))
