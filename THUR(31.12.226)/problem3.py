# Library Management

class Library:
    def __init__(self,book,author):
        self.book=book
        self.author=author
        self.status="Available"
    def issue(self):
        if self.status=="Available":
            self.status="Issued"
            print("Book issued")
        else:
            print("Book not available")
    def return_book(self):
        self.status="Available"
        print("Book returned")
    def display(self):
        print("Book:",self.book)
        print("Author:",self.author)
        print("Status:",self.status)
book=input("Enter book name: ")
author=input("Enter author name: ")
l=Library(book,author)
l.issue()
l.display()
l.return_book()
l.display()