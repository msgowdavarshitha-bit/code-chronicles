class Book:
    def __init__(self,book_name,author,price):
        self.book_name=book_name
        self.author=author
        self.price=price

class Library:
    def __init__(self,library_name,book):
        self.library_name=library_name
        self.book=book

    def display_library(self):
        print("===========LIBRARY AND BOOK INFORMATION===========")
        print("Library Name: ",self.library_name)
        print("Book Name: ",self.book.book_name)
        print("Author: ",self.book.author)
        print("Price: ",self.book.price)


b_n=input("Enter book name: ")
a=input("Enter author name: ")
p=float(input("Enter book price: "))
l_n=input("Enter library name: ")

b1=Book(b_n,a,p)
l1=Library(l_n,b1)

l1.display_library()

del l1
print("Book Name: ",b1.book.book_name)
print("Author: ",b1.book.author)
print("Price: ",b1.book.price)