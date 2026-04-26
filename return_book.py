from utils import books
def return_book():
    book_name = input("Enter Book Name:").upper()
    if(book_name in books and books[book_name]["available"]== False):
        used_days = int(input("Enter Days Used:"))
        fine= 0
        if(used_days>7):
            late_days = used_days-7
            fine = late_days*10
        print("Fine:",fine)

        books[book_name]["available"]= True
        books[book_name]["student"]= ''
        books[book_name]["days"]= 0
        print("Book Returned")
    else:
        print("Book was not issued")        

