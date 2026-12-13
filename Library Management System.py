class Library:
    def __init__(self, book_name, author, available_copies):
        self.__book_name = book_name
        self.__author = author
        self.__available_copies = available_copies
    def borrow_book(self):
        if self.__available_copies > 0:
            self.__available_copies -= 1
            print("Book borrowed successfully!")
        else:
            print("No copies available!")
    def return_book(self):
        self.__available_copies += 1
        print("Book returned successfully!")
    def get_available_copies(self):
        return self.__available_copies
book_name = input("Enter Book Name: ")
author = input("Enter Author Name: ")
available_copies = int(input("Enter Available Copies: "))
b = Library(book_name, author, available_copies)
b.borrow_book()
print("Available Copies:", b.get_available_copies())
b.return_book()
print("Available Copies:", b.get_available_copies())
