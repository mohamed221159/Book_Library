def writeAllBooks(books):
    try:
        fileObject = open("books.txt","w")
    except Exception as e:
        print(e)
        return False
    else:
        fileObject.writelines(books)
        return True

def createNewBook(book):
    try:
        fileObject = open("books.txt","a")
    except Exception as e:
        print(e)
        return False
    else:
        fileObject.write(book)
        return True

def getAllBooks():
    try:
        fileObject = open("books.txt","r")
    except Exception as e:
        print(e)
        return False
    else:
        books = fileObject.readlines()
        return books

def searchBookByID(bookId):
    #check the book in file
    allBooks = getAllBooks()
    for book in allBooks:
        bookDetails = book.split(":")
        if bookDetails[0] == str(bookId):
            bookIndex = allBooks.index(book)
            return bookIndex
    else:
        return False

def deleteBookFromFile(bookId):
    #delete the book from the list
    bookIndex = searchBookByID(bookId)
    allBooks = getAllBooks()
    del allBooks[bookIndex]
    #write the list to the file
    deleted = writeAllBooks(allBooks)
    return deleted

def updateInfoToFile(bookIndex,bookInfo):
    allBooks = getAllBooks()
    allBooks[bookIndex] = bookInfo
    updated = writeAllBooks(allBooks)
    return updated