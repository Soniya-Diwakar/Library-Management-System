from utils import books
def add():
    book_name = input("Enter Book Name To Add:").upper()
    if(book_name in books):
        print("Book already exists")
    else:
        books[book_name]= {
            'available':True,
            'student':'',
            'days':0
        }
        print("Book Added:{book_name}")            