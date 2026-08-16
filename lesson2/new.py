# This is is my variable
line = "This is my variable"

print("Hello", end=" ")
print("World")


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

class Book(Library):
    def title(self, title):
        self.title = title
    def author(self, author):
        self.author = author
    def checkout(self):
        print(f"{self.title} by {self.author} has been checked out from {self.name}.")


