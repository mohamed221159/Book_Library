from bookValidation import createBook,listAllBooks,deleteBook,editBook
def mainMenu():
    choice = input("""Please Choice From Menu :
c----> Create book
l----> List Books: 
e----> Edit Book 
d----> Delete Book: """)
    if choice in ["c","l","e","d"]:
        if choice == 'c':
            createBook()
        elif choice == 'd':
            deleteBook()
        elif choice == 'e':
            editBook()
        else:
            listAllBooks()
    else:
        print("Please Enter your Choice")
        return mainMenu() 

mainMenu()