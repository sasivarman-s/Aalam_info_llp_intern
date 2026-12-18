class Vehicle : 
    def __init__(self,type,price,customer_name):
        self.type = type
        self.price = price
        self.customer_name = customer_name 
        print("Details Saved-> ",type," ",price," ",customer_name)

    def printDetails(self):
        print("Vehicle: ",self.type)
        print("Price: ",self.price)
        print("Name: ",self.customer_name)
        print("--------------------------------")


c1 = Vehicle("Bike",200000,"selvam")
c2 = Vehicle("Car",1500000,"sasivarman")

c1.printDetails()
c2.printDetails()
