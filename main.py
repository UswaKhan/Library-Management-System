# Libaray Mangement System

# Make a class called Libaray, make sure you make two variables no_of_books and books.
# Books is a list and no_of_books is an integer
# Create a method that add books in list and the no_of_books should increases with addition of books in list
# Also make a method that checks whether the no_of_books is equal to the len(books)

class Library:
    def __init__(self):
        self.books = []
        self.no_of_books = 0
        
    def add_book(self, book_name):
        self.books.append(book_name)
        self.no_of_books += 1
        
    def books_count(self):
        if self.no_of_books == len(self.books):
            print("Your code is valid.")
        else:
            print("Your code is invalid.")
            
    def display_books(self):
        print("\nList of Books in Library:")
        for index, book in enumerate(self.books, start=1):
            print(f"{index}. {book}")
            
    def total_books(self):
        print(f"Total Books Recorded: {self.no_of_books}")
            
    
obj = Library()

while True:
    print("\nChoose one:\n 1. Add a Book\n 2. Total No of Books\n 3. List of Books\n 4. Exit\n")
    
    choice = int(input("Enetr option: "))
    match choice:
        case 1:
            book_name = input("Enter book name: ")
            obj.add_book(book_name)
        case 2:
            obj.total_books()
        case 3:
            obj.display_books()
        case 4:
            exit()
        case _:
            print("Invalid Input")
        

    
        
        
    

        