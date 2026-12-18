class Father():
    def he(self):
        print("father has money.")

class Mother():
    def she(self):
        print("mother has food.")

class son(Father,Mother):
    def me(self):
        print("dont have anything.")

s1 = son()
s1.me()
s1.he()
s1.she()                        