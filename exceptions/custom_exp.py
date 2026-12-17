from random import randint

class MinorAgeError(Exception):
    pass

try:
    print("Welcome to the party, this is only Major age party.\n -----age must be 18 or greater than 18.-----")
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    if(name.isdigit()):
        raise ValueError()

    if(age<18):
        raise MinorAgeError()

    id = randint(17122026,18122027)
    print("Details:\n Name: ",name,"\n Age: ",age,"\n Ticket Number: ",id)

except ValueError :
    print("Please enter valid details.")
except MinorAgeError :
    print("We sorry ",name," you are not allowed.")        
except Exception as e:
    print(e) 
else :
    print("Thanks for visiting us!...")   
finally:
    print("Program ended.")
  