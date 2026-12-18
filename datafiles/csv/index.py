import csv 

with open("sample.csv","r") as f:
    data = csv.reader(f)

    for row in data:
        print(row)