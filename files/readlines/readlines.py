with open("sample.txt","r") as f:
    data  = f.readline()
    print(data)
    data = f.readlines()
    print(data)
    