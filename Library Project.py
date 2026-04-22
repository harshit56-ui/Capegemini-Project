def library():
    while True:
        print('menu')
        print('1.add_book')
        print('2.show_book')
        print('3.issue_book')
        print('4.return_book')
        print('5.Exit')

        choice = int(input('Enter an choice'))
        if choice == 1:
            add_book()
        elif choice == 2:
            show_book()
        elif choice==3:
            issue_book()
        elif choice==4:
            return_book()
        elif choice==5:
            print('Thank You')
            break 
        else:
            print('Invalid Choice')       

books=[]
issued_books=[]
def add_book():
    name = input('enter the name of book:')
    books.append(name)
    print(name,'book is added')         

def show_book():
    if len(books)==0:
        print('no books available')
    else:
        print('Available books')
        for b in books:
            print(b)    

def issue_book():
    if len(books)==0:
        print('no books available')
        return
    else:
        show_book
        name= input('book you want to issue:')
        if name in books:
            issued_books.append(name)
            books.remove(name)
            print(name,'is issued')
        else:
            print(name,'not available')   

def return_book():
    name = input('enter the book name')
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print(name,'is return')
    else:
        print(name,'is not issued')    
library()        