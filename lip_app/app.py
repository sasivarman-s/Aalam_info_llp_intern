from json import loads,dumps,JSONDecodeError
from os import remove

books = {}

"""Cred contains  Author, description, edition as list[]"""
"""[Author:[]  ||  description :[]   ||   edition:[]"""
cred = {}

print("------------------ SV LIBRARY ADMIN PANEL 📖📚 -------------------")
print("Here you can manage the library's Database such as add,take,delete abd view.")

while(True):
    print("Choose an option.")
    print("press 0 or less than 0 to exit.")
    print("1.Add a book.")
    print("2.take a book.")
    print("3.delete a book field.")
    print("4.view all books details on database.")

    while True:
        try: 
            ch = int(input("Enter choice: "))

            if(ch>4):
                 raise ValueError()
            
            break
        except ValueError :
             print("-------- please enter a valid numerical option (1 to 3) --------")
        except Exception :
             print("something wrong on user input.")     
            
    if(ch<=0):
        try:
            remove("data.txt")
        except FileNotFoundError:
            print("file not found.")
        except Exception :
            print("something went wrong on file deletion.")         
        print("___________________________________")
        print("      THANKS FOR USING❤️")
        print("___________________________________")
        print("all data deleted and exited...")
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

                print("-------------------------------------------------------------------------------------")
                print("Book added:",b," count of book:",books[b])
                print(f"Details: Author:{cred[b][0]} | Description:{cred[b][1]} | Edition:{cred[b][2]}")
                print("-------------------------------------------------------------------------------------")  

            else:
                athr = input("Enter author: ")
                dsption = input("Enter description: ")
                etion = input("enter the edition: ")
                books[b] = 1
                lst = [athr,dsption,etion]
                cred[b] = lst
                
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

                print("----------------------------------------------------------------------------------")
                print("new book added:",b," count:",books[b])
                print(f"Details: Author:{cred[b][0]} | Description:{cred[b][1]} | Edition:{cred[b][2]}")
                print("----------------------------------------------------------------------------------")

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
                        print("-------------------------------------------------------------------------")
                        print("Book:",b," is out of stock.")
                        print("-------------------------------------------------------------------------")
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

                        print("----------------------------------------------------------------------------------")
                        print("the book ",b," is taken from stock.")
                        print(f"Details: Author:{cred[b][0]} | Description:{cred[b][1]} | Edition:{cred[b][2]}")
                        print("----------------------------------------------------------------------------------") 
              else:
                   print("---------------------------------------------------------")
                   print("The book ",b," is not available now.")
                   print("---------------------------------------------------------")

        case 3:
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

            b = input("enter the book field:")
            b = b.lower()

            if b in books.keys():
                del books[b]
                del cred[b]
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

                print("-----------------------------------------------------")
                print("book field and its' details deleted successfully.")
                print("-----------------------------------------------------")                               
            else:
                print("--------------------------------------------------")
                print("book field not exist in database.")    
                print("--------------------------------------------------")

        case 4:
              try:
                print("All books available on Database as follows,")
                for b in books.keys():
                    print("-----------------------------------")
                    print("Book:",b)
                    print("Author:",cred[b][0])
                    print("Description:",cred[b][1])
                    print("Edition:",cred[b][2])
                    print("-----------------------------------")
              except Exception:
                   print("something went wrong on DB view.")      
                   