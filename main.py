class Library:
    def __init__(self,list,name):
        self.booklist=list
        self.name=name
        self.lendict={}
    def display(self):
        print(f"We have following books in the library :{self.name}")
        for book in self.booklist:
            print(self.booklist)
    def lendbook(self,user,book):
        if book not in self.lendict.keys():
            self.lendict.update({book:user})
            print("you can now take this book,its updated")
        else:
            print("the book is already used by {self.lendict[book]}")
    def addbook(self,book):
        self.booklist.append(book)zz
        print("The book has been added to booklist")
    def returnbook(self,book):
        self.lendict.pop(book)
if __name__=="__main__":
    books=Library(["python","Rich poor dad ","Harry potter" , "C++ Basics"],"Lets update skill")
    while (True):
        print("welcome to our library, enter your choice to continue")
        print("1. Display books ")
        print("2. lend a book")
        print("3. add a book")
        print("4. return book ")
        u_choice=input()
        if u_choice not in ['1','2','3','4']:
            print("enter the valid option")
            continue
        else:
            u_choice=int(u_choice)

        if u_choice==1:
         books.display()

        elif u_choice==2:
          book=input("enter the name of your book of your choice")
          user=input("enter the name of user :")
          books.lendbook(user,book)

        elif u_choice==3:
            book=input("enter the name of the book of your choice you would like to add")
            books.addbook(book)

        elif u_choice==4:
            book=input("enter the name of the book you would like to return ")
            books.returnbook(book)

        else:
            print("not the valid option ")