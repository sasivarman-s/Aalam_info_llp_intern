from abc import ABC,abstractmethod

class Father(ABC):

    @abstractmethod
    def skills(self):
        pass

class Son(Father):
    def skills(self):
        print("gaming,coding")

class Daughter(Father):
    def skills(self):
        print("singing,coding")     


s1 = Son()
s1.skills()
d1 = Daughter()
d1.skills()      
