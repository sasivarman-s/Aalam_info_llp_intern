password = input("Enter password: ")

if password and (password[0].isdigit() or len(password) < 8):
    print("Incorrect Password")
else:
    print("Correct Password")