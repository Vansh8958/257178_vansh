#task
#Write a python code on book system
# make function and store the data in dictionary atleast five books
#user call the number of the book and that book need to be display

def book_system():
    books={1:"theory of relativity", 2:"jack wisdom", 3:"jonas side", 4:"back to work", 5:"To my wife"}
    print("Available books:")
    number = int(input("\n Enter the book number: "))

    if number in books:
        print(f"you selected:{books[number]}")
    else:
        print("Book not found.")
book_system()       