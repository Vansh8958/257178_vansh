# def book_system():
#     books={1:"theory of relativity", 2:"jack wisdom", 3:"jonas side", 4:"back to work", 5:"To my wife"}
#     print("Available books:")
#     number = int(input("\n Enter the book number: "))

#     if number in books:
#         print(f"you selected:{books[number]}")
#     else:
#         print("Book not found.")
# book_system()       
def book_system():
    books={1:"theory of relativity", 2:"jack wisdom", 3:"jonas side", 4:"back to work", 5:"To my wife"}
    print("Available books")

    number= int(input("Enter book number\n"))
try:
    if number in books:
        print(f"you selected:{books[number]}")
    else:
        print("Book not found...")
    
book_system()

