#  set (set methods: union, intersection, difference, add, remove)

a = {1,2,3,4,5}
b = {5,6,7,8,9}
print("a-->b")
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))
print(a.symmetric_difference(b))
print("-------------------------------")
print("b-->a")
print(b.union(a))
print(b.intersection(a))
print(b.difference(a))
print(b.symmetric_difference(a))