with open("sample.txt", "w+") as f:
    data = 0
    f.write(f"datas: {data+1}")
    content = f.read()
    print(content)