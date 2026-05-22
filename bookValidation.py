import time
from fileValidation import createNewBook,getAllBooks,searchBookByID,deleteBookFromFile,updateInfoToFile

def validStr(message):
    value = input(message)
    if value.isdigit() or value.isspace() or not value:
        print("Please Enter String")
        return validStr(message)
    return value

def validInt(message):
    value = input(message)
    if value.isdigit():
        return int(value)
    print("Please Enter Number")
    return validInt(message)

def createBookInfo():
    title = validStr("Please Enter Book Title: ")
    description = validStr("Please Enter Book Description: ")
    year = validInt("Please Enter Book Year: ")
    return title,description,year

def createBook():
    print("create New book")
    bookDetails = createBookInfo()
    #bookDetails = list(bookDetails)
    bookId = round(time.time())
    #bookDetails.insert(0,bookId)
    bookInfo = f"Id: {bookId}  Name: {bookDetails[0]}  Description: {bookDetails[1]}  Year: {bookDetails[2]}\n"
    addNewBook = createNewBook(bookInfo)
    if addNewBook:
        print("New Book is Added")

def listAllBooks():
    books = getAllBooks()
    print("List of All Books")
    if books:
        for book in books:
            print(book.strip())

def deleteBook():
    listAllBooks()
    bookId = validInt("Please Enter Book id you want Delete: ")
    #search all book contain the id
    deleted = deleteBookFromFile(bookId)
    if deleted:
        print("Book Deleted Successfully")
        print("---------------------------------------------")
        listAllBooks()

def editBook():
    listAllBooks()
    bookId = validInt("Please Enter Book id you want Edit: ")
    bookIndex = searchBookByID(bookId)
    if bookIndex or bookIndex == 0:
        print("Please Edit the Book Info")
        bookInfo = createBookInfo()
        updatedBook = f"Id: {bookId}  Name: {bookInfo[0]}  Description: {bookInfo[1]}  Year: {bookInfo[2]}\n"
        #send new data to file
        updated = updateInfoToFile(bookIndex,updatedBook)