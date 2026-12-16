import sys
name = input("enter your name : ")  #default return type string
age = int(input("enter your age: "))  #typecasting

num1,num2 = input("enter: ").split()

sys.stdout.write("Hello, World!...\n")

print(name," , ",age)

print(num1," , ",num2)