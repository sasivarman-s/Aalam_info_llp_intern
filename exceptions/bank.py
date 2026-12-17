class InsufficientBalance(Exception):
    pass

balance = 1000

while(1):
    print("Welcome to Withdraw portal, here you can withdraw you money rapidly.")
    try:
        name = input("Enter your name: ")

        if(name.strip() == "-1"):
            print("thanks for using, bye.")
            break

        if(name.isdigit()):
            raise ValueError("Please enter valid name as word.")
        
        age = int(input("Enter your age: "))
        print("Balance: ",balance)
        withdraw = int(input("Enter withdraw money."))

        if(balance<withdraw):
            raise InsufficientBalance("Insufficient balance in account.")
        balance = balance - withdraw
        print("Money debited successfully.")
        print("Withdraw :",withdraw,"\n new balance :",balance)

    except ValueError as e :
        print(e)
    except InsufficientBalance as e:
        print(e)
    except Exception as e:
        print(e)        
    else:
        print("process finished.")
    finally:
        print("______________________________________________________________________")    