import os

path = os.getcwd()
print("Path: ",path)

os.mkdir("deletion")

os.remove("dummy.C")

os.rename("base.py","index.py")