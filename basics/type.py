#implicit type conversion
a=10
b=15.0
c=a+b
print(c," ",type(c))

# explicit type conversion
num = 1989
st = "Sasivarman"
my_tuple = (("name","sasi"),("age",18),("work","SDE"))
print(num)
print(list(st))
print(tuple(st))
print("Dict = ",dict(my_tuple))
print("complex", complex(1,2))
print(set(st))
print(float(num))
print(str(num))
print(bool(num))