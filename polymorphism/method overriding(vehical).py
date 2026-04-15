class vehical:
    def start(self):
        print("vehicla starting")
    
class car(vehical):
    def start(self):
        print("car engine starting")

v = vehical()
c = car()

v.start()
c.start()