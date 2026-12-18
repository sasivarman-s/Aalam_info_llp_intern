class Father():
    def work(self):
        print("father is working.")

class Son(Father):
    def work(self):
        # super().work()  calls overidded parents method.
        print("son is working.")

f = Father()
f.work()
s = Son()
s.work()