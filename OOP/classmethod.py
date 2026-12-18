class Country:
    country = "India"

    def __init__(self,name):
        self.name = name

    @classmethod
    def change_country(cls,change):
        cls.country = change   

    def printAll(self):
        print(self.name)
        print(self.country) 
        print("-----------------")   


c1 = Country("Sasivarman")
c1.printAll()

Country.change_country("USA")
c2 = Country("Robert Downy jr")
c2.printAll()

c3 = Country("Jakie")
Country.change_country("Japan")
c3.printAll()

c4 = Country("Gojo satoru")
c4.printAll()

