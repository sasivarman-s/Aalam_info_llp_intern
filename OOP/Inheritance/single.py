class Father:
    def intro(self):
        print("this is a intro from father class")

class Son(Father):
    def say(self):
        print("this is inherited from father class")

S1 = Son()
S1.intro()        
S1.say()