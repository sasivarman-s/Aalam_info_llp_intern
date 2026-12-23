from json import loads,dump,loads,dumps,JSONDecodeError

books = {
    "OS" : 3,
    "DBMS" : 4,
    "DSA" : 4,
    "OOPs" : 3,
    "AIML" : 3
}

while(True):
    print("Choose an option.")
    print("press -1 to exit.")
    print("1.Add a book.")
    print("2.take a book.")
    ch = int(input("Enter choice: "))
            
    if(ch==-1):
        break

    match ch:
        case 1:
            b = input("Enter book: ")
            if b in books.keys():
                books[b] = books[b] + 1

                try:
                    with open("data.txt" , "w+") as f:
                        dict2str = dumps(books)
                        f.write(dict2str)
                except FileNotFoundError :
                    print("file not found.")        
                except FileExistsError:
                    print("file doesn't exist.")
                except  JSONDecodeError:
                    print("JSON code error.")   
                except Exception:
                    print("something went wrong.") 

                print("---------------------------------------------")
                print("Book added:",b," count of book:",books[b])
                print("---------------------------------------------")  
                
            else:
                books[b] = 1

                try:
                    with open("data.txt" , "w+") as f:
                        dict2str = dumps(books)
                        f.write(dict2str)
                except FileNotFoundError :
                        print("file not found.")        
                except FileExistsError:
                        print("file doesn't exist.")
                except  JSONDecodeError:
                        print("JSON code error.")   
                except Exception:
                        print("something went wrong.")

                print("-------------------------------------------")
                print("new book added:",b," count:",books[b])
                print("-------------------------------------------")
            