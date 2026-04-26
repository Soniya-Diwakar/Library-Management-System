from utils import books
def issue():
    book_name = input("Enter Book Name:").upper()
    
    if(book_name in books and books[book_name]["available"]):
        student = input("Enter Student Name:")
        days = int(input("Issued For How Many Days:"))
        books[book_name]["available"] = False
        books[book_name]["student"] = student
        books[book_name]["days"] = days
        
        print("Book Issued Successfully")

    else:
        print("Book Not Available")

