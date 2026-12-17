with open("sample.txt","r+") as f:
    data = f.read()
    print(data)
    f.write("1st data\n")