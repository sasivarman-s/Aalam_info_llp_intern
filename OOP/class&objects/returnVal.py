class Give:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def div(self):
        return int(self.a / self.b)


g1 = Give(10,5)
g1add = g1.add()  
g1sub = g1.sub()
g1mul = g1.mul()
g1div = g1.div()

print(g1add)
print(g1sub)
print(g1mul)
print(g1div)