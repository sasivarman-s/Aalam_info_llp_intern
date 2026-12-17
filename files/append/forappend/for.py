lst = ["Html","Css","Js","React","Express","Node","python","java","C"]

with open("for.txt","a") as f:
    for i in lst:
        f.write(f"{i}\n")

    print("done")    