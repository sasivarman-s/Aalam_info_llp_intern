try:
    f = open("sample.txt","r")
    data = f.read()
    print(data)
    f.close

except Exception as e :
    print(e)   