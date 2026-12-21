class Animal:
    def animal(self):
        print("This is a animal.")

class Dog(Animal):
    def dog(self):
        print("this is a dog.")

class Cat(Animal):
    def cat(self):
        print("this is a cat.")

class puppy(Dog):
    def pup(self):
        print("This is a puppy from dog.")

d = Dog()
d.dog()
d.animal()
c= Cat()
c.cat()
c.animal()
p = puppy()
p.pup()
p.dog()
p.animal()