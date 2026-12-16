# list methods: append, extend, insert, pop, sort, etc

lst = [1,2,3,4,5,6,7,8,9,10]

if lst == sorted(lst):
    print("already sorted.")
else:
    print(sorted(lst))    
    
print(lst[1::2])
print(lst[::2])
