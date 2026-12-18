class Stduent:
    college = "Msec"          # class variable
    department = "CSE"        # class variable

    def __init__(self,name,roll_no):
        self.name = name               # instance variable
        self.roll_no = roll_no         # instance variable

    def printAll(self):
        print("Name:",self.name)    
        print("Roll number:",self.roll_no)
        print("Department:",self.department)
        print("College:",self.college)


c1  = Stduent("sasi",253115100)
c1.printAll()
c2 = Stduent("tamil",232309399)
c2.college = "St.thomas"
c2.department = "B.COM"
c2.printAll()
