import json

with open("final.txt","r+") as f:
    data = f.read()
    print(data)
    jsn = json.loads(data)
    print(type(jsn))