class Detail:
    def __init__(self,name):
        self.__name = name

    def getname(self):
        return self.__name

    def changename(self,new_name):
        self.__name = new_name


    def show(self):
        print(self.__name) 

d1 = Detail("sasivarman")

print(d1.getname())
d1.changename("Doom!")

print(d1.getname())