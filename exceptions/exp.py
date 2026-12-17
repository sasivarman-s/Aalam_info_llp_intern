class Invalidpassword(Exception):
    pass

try:
    password =input("enter: ")

    if len(password)<8:
        raise Invalidpassword("Invlid password")

    print("password: ",password)

except Invalidpassword as e :
    print(e)
except Exception as e :
    print(e)   
else:
    print("password saved.")
finally:
    print("program ended.")           
