# str (string methods: split, join, strip, replace, format, etc.)

name = " sasivarman "
age = 18

""""
print("Length: ",len(name))
print(name.strip().capitalize())
print(name.upper())
print(name.replace("sasivarman","Sasivarman.S"))
print(name.strip())
print(name*2)
Cname = "S." + name[1:]
print(Cname)
"""
print(f"Name:{name}, Age: {age}")

s = "My name is{}and my age is {}".format(name,age)
print(s)

print("My name is{}and my age is {}".format(name,age))