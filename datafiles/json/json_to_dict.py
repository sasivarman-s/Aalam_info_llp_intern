import json

try:
    data = '{"name" : "sasi" , "age" : 18 ,  "marks" : [10,20,30]}'
    d = json.loads(data)
    print(d)
    print(type(d["name"]))
    print(type(d["age"]))
    print(type(d["marks"]))
    print(d["marks"])
    print(d["marks"][2])

except json.JSONDecodeError as e:
    print("json code error.")
except Exception :
    print("something")    