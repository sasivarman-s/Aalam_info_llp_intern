class Specious():
    def what_specious(self):
        print("This is a predator specious.")

class Dinosour(Specious):
    def Tell_dino(self):
        print("This is dinosour from animal specious.")

class Chicken(Dinosour):
    def tell_chicken(self):
        print("this is a chicken from dinosour.")

class chick(Chicken):
    def tell_chick(self):
        print("this is a chick from chicken.")        


s1 = chick()
s1.tell_chick()
s1.tell_chicken()
s1.Tell_dino()
s1.what_specious()        