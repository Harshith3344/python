
books = 3
print("total no of books in this library:", 3)
class book:
    def __init__(self,name,author):
        self.name = name
        self.author = author

    def about(self):
        print("Book name:", self.name)
        print("Book author:", self.author)

b = book("akbar and birbal funny stories" ,"Harshith")

b.about()

choise = input("Do you want to purchase this book(yes / no): ")

if choise == "yes":
    books = books - 1
    print("no of books at present:", books)

    return1 = input("for returning this book press R : ")
    if return1 == "R":
        books = books+1
        print("no of books at present:", books)
    else:
        print("please enter R")

else:
    print("okay try another book\n")



class book1:
    def __init__(self,name,author):
        self.name = name
        self.author = author

    def about(self):
        print("Book name:", self.name)
        print("Book author:", self.author)

b = book("grandma bed time stories" ,"Rutwika")

b.about()

choise = input("Do you want to purchase this book(yes / no): ")

if choise == "yes":
    books = books - 1
    print("no of books at present:", books)

    return1 = input("for returning this book press R : ")
    if return1 == "R":
        books = books+1
        print("no of books at present:", books)

else:
    print("okay try another book\n")

class book2:
    def __init__(self,name,author):
        self.name = name
        self.author = author

    def about(self):
        print("Book name:", self.name)
        print("Book author:", self.author)

b = book("fairy tales" ,"Silpa")

b.about()

choise = input("Do you want to purchase this book(yes / no): ")

if choise == "yes":
    books = books - 1
    print("no of books at present:", books)

    return1 = input("for returning this book press R : ")
    if return1 == "R":
        books = books+1
        print("no of books at present:", books)
    else:
        print("please enter R")

else:
    print("okay try another book\n")


