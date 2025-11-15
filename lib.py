class Book:
    def __init__(self, name, author, year, data=None):
        self.name = name
        self.author = author
        self.year = year
        self.data = "unlimit"

    def get_name(self):
        return self.name

    def get_book(self):
        return f"'{self.name}' book from author- '{self.author}' writed-{self.year} limit-{self.data}"

    def get_author(self):
        return self.author

    def get_name(self):
        return self.name

    def set_name(self, name):      #14-24 lines not acually using
        self.name = name           #but they can be used in future

    def set_author(self, author):
        self.author = author

    def set_year(self, year):
        self.year = year

    def set_data(self, data):
        self.data = data


class User:
    def __init__(self, name):
        self.name = name
        self.us_booklist = []
        lib.all_users.append(self)

    def get_booklist(self):              #this function is not using only to show user's books list
        res = []
        for index, book in enumerate(self.us_booklist):
            res.append(book.get_book())
        return res

    def add_book(self, bookname, data):                    #this function is using to add book into user's booklist
        us_book = lib.remove_book(bookname)                #and the same time remove it from library's booklist
        us_book.set_data(data)                             #type(bookname) => str
        self.us_booklist.append(us_book)
        lib.rentors.append(self)


    def return_book(self, bookname):                       #this function is removing book from from user's booklis
        for index, book in enumerate(self.us_booklist):    #the same time adding it into library with unlimited returning data
            if book.get_name() == bookname:
                lib.add_book(self.us_booklist.pop(index))
                lib.rentors.remove(self)
            else:
                print("book was not found")
                return False


class Library:
    def __init__(self):
        self.all_users = []
        self.rentors = []
        self.booklist = []

    def get_book(self):                #this function helps to get library's booklist
        print("library's booklist")
        for book in self.booklist:
            print(book.get_book())

    def get_users(self):               #this function used to get all users
        uslist = []
        for name in self.all_users:
            uslist.append(User(name))
        if uslist:
            return uslist
        else:
            return "empty"

    def get_user_index(self, username):           #this function is used to find user index with his name
        for index, user in enumerate(self.all_users):
            if user.name == username:
                return index

    def remove_book(self,bookname, key=None): #this method is used to remove book from library's bookslist
        if key is None:
            for index, book in enumerate(self.booklist):
                if book.get_name() == bookname:
                    return self.booklist.pop(index)

        if key == "name":
            for index, book in enumerate(self.booklist):
                if bookname == book.get_name():
                    return self.booklist.pop(index)


    def add_book(self, book): #just sets book's data into unlimit and add to booklist
        book.set_data("unlimited")
        self.booklist.append(book)

    def all_rentors(self):
        for rentor in self.rentors:
            print(f"rentor- {rentor.name}")

lib = Library()
book1 = Book("1984year", "George Orwell", "1949")
lib.add_book(book1)
book1 = Book("To Kill a Mockingbird", "Harper Lee", "1960")
lib.add_book(book1)
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "1925")
lib.add_book(book1)
book1 = Book("Pride and Prejudice", "Jane Austen", "1813")
lib.add_book(book1)
user = User("bob")
a = 1
while a > 0:
    try:
        if a == 1:
            answ = input(">to create and add the book into library tap/cb/\n"
                         ">to create an user tap /cus/\n"
                         ">to see library books tap /displaylib/\n"
                         ">to see all users tap /allus/\n"
                         ">to make user rent the book tap /usrent/\n"
                         ">to return book tap /usreturn/\n"
                         ">to see user booklist tap /uslist/\n"
                         ">>>")
            a += 1
        else :
            answ = input(">>>")
        if answ == "cb":
            name = input("enter the name of the book: ")
            author = input("enter the author of the book: ")
            year = input("enter the year of the book: ")
            example_book = Book(name, author, year, "")
            lib.add_book(example_book)

        if answ == "cus":
            name = User(input("enter the name of the user"))


        if answ == "displaylib":
            print("___________")
            lib.get_book()
            print("___________")

        if answ == "allus":
            for user in lib.all_users:
                print(f"user -{user.name}")

        if answ == "usrent":
            # def rent_book(self, username, bookname, data):
            username = input("input name of the user:> ")
            bookname = input("input name of the book:> ")
            data = input("enter the last data of renting the book:> ")
            user = lib.all_users[lib.get_user_index(username)]
            user.add_book(bookname, data)

        if answ == "usreturn":
            username = input("input name of the user")
            bookname = input("input name of the book:> ")
            user = lib.all_users[lib.get_user_index(username)]
            user.return_book(bookname)

        if answ == "uslist":
            username = input("input name of the user")
            user = lib.all_users[lib.get_user_index(username)]
            print(user.get_booklist())

        if answ == "librentors":
            lib.all_rentors()

        if answ == "exit":
            break
    except TypeError:
        print("not found")
