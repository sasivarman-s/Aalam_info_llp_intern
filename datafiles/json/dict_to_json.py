import json

try:
    dic = {
        "name" : "sasi",
        "age" : 18,
        "marks" : [10,20,30]
    }

    jsn = json.dumps(dic)
    print(jsn)
    print(type(jsn))
    print(jsn["name"])

except json.JSONDecodeError :
    print("json code error")
except Exception :
    print("something")        