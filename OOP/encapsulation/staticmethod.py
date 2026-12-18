class Maths:

    @staticmethod
    def add(a,b):
        print(a+b)

    @staticmethod
    def sub(a,b):
        print(a-b)

    @staticmethod
    def mul(a,b):
        print(a*b)

    @staticmethod
    def div(a,b):
        print(int(a/b))

# 1st way to call by creating object
m1 = Maths()
m1.add(10,20)
m1.sub(10,5)
m1.mul(2,5)
m1.div(10,2)

print("____________________________")

# 2nd way to call calling by class name
Maths.add(10,20)
Maths.sub(10,5)
Maths.mul(2,5)
Maths.div(10,2)