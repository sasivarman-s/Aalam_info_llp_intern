import json

data = '{"name" : "sasivarman" , "age" : 18}'

with open("final.txt","w+") as f:
    d = json.loads(data)
    f.write(data)
    print(d)
    print("done")