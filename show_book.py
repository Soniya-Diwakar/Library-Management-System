from utils import books 
def show():
    if len(books)==0:
        print("No books available")
    
    else:
        for book,data in books.items():
            print("\nBook:",book)
            print("Available:",data["available"])
            
            if(data["available"]==False):
                print("Issued To:", data["student"])
                print("Days:",data["days"])
