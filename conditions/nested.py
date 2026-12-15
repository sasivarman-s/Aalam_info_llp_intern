marks = int(input("Enter mark: "))

if(marks>90):
    if(marks>95):
        print("A+")
    else:
        print("A")    
elif(marks>=80):
    print("B")
elif(marks>=70):
    print("C")
elif(marks>=60):
    print("D")
elif(marks>=50):
    print("E")    
else:
    print("F")                