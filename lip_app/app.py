from json import loads,dump,loads,dumps,JSONDecodeError

books = {
    "os" : 3,
    "dbms" : 4,
    "dsa" : 4,
    "oops" : 3,
    "aiml" : 3
}

while(True):
    print("Choose an option.")
    print("press -1 to exit.")
    print("1.Add a book.")
    print("2.take a book.")
    print("3.delete a book field.")

    while True:
        try: 
            ch = int(input("Enter choice: "))
            break
        except ValueError :
             print("----- please enter a valid integer -----")
        except Exception :
             print("something wrong on user input.")     
            
    if(ch==-1):
        break

    match ch:
        case 1:
            b = input("Enter book: ")
            b= b.lower()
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

        case 2:
              print("the books available in stock.")

              try:
                with open("data.txt","r+") as f:
                    stocks = f.read()
                    print(stocks)
              except FileNotFoundError : 
                   print("File not found.")
              except FileExistsError : 
                   print("file doesn't error.")
              except JSONDecodeError:
                   print("JSON code error.")   
              except Exception:
                   print("something went wrong.")                 

              b= input("Enter the want to take:")
              b = b.lower()
              if b in books.keys(): 
                   if books[b] == 0:
                        print("-------------------------------------------")
                        print("Book:",b," is out of stock.")
                        print("-------------------------------------------")
                   else :
                        books[b] = books[b] -1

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

                        print("-----------------------------------------------")
                        print("the book ",b," is taken from stock.")
                        print("-----------------------------------------------") 
              else:
                   print("---------------------------------------------------------")
                   print("The book ",b," is not available now.")
                   print("---------------------------------------------------------")

        case 3:
            b = input("enter the book field:")
            b = b.lower()
            try:
                with open("data.txt","r+") as f:
                    data = f.read()
                    print("The books available:")
                    print(data)
            except FileNotFoundError :
                 print("file not found.")
            except FileExistsError : 
                print("file doesn't error.")
            except JSONDecodeError:
                 print("JSON code error.") 
            except Exception:
                 print("something went wrong.")                      
            if b in books.keys():
                del books[b]
                try:
                     with open("data.txt","w+") as f:
                          data = dumps(books)
                          f.write(data)
                except FileNotFoundError:
                     print("file not found.")
                except FileExistsError :
                     print("file doesn't exist.")
                except JSONDecodeError :
                     print("JSON code error.")
                except Exception:
                     print("something went error.")

                print("------------------------------------------")
                print("book field deleted successfully.")
                print("------------------------------------------")                               
            else:
                print("-------------------------------------------")
                print("book field not exist in database.")    
                print("-------------------------------------------")