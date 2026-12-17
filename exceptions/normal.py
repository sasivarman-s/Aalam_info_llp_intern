try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(int(a/b))
except ValueError as e : 
    print("Please enter a valid integer. ",e)
except NameError as e: 
    print("Check whether all variables are defined before going to do operations.")  
except ZeroDivisionError as e :
    print("Zero division is illegal in python. ",e)
except KeyboardInterrupt as e : 
    print("don't touch the keyboard. ",e)    
except Exception as e: 
    print("Unknown error caught: ", e) 
else : 
    print("Restart the program to do again.")
finally : 
    print("Program Ended...")                 