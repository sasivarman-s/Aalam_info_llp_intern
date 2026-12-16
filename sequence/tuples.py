#tuple (tuple methods: count, index)

# tup = (1,"sasi",3.15,[1,2])
# print(len(tup)," ",tup," ",tup[3][1])

# tup = ("sasi","varman","CSE")
# a,b,c = tup
# print(a,b,c)

# lst = [1,2,3,4,5]
# list_to_tup = tuple(lst)
# print(list_to_tup)

tup = (1,2,3,2,"apple","banana","mango")
print(tup.count("banana"))
print(tup.index("banana"))
