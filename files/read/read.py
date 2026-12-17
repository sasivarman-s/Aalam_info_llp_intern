f = open("read.txt","r")
data = f.read()
print(data)
f.close()

print("-----------------------------------------------")

with open("read.txt","r") as f:
    data = f.read()
    print(data)