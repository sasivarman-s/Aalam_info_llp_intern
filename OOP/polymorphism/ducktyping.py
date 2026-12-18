class Dog:
    def sound(self):
        print("bark")

class Cat:
    def sound(self):
        print("meow")

class Cow:
    def sound(self):
        print("mooooo")

def makesound(Animal):
    Animal.sound()

d = Dog()
c = Cat()
co = Cow()

makesound(d)
makesound(c)
makesound(co)