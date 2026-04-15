class person:
    def details(self):
        print("person details")

class employee(person):
    def details(self):
        print("employee details")

class manager(employee):
    def details(self):
        print("manager details")

p = person()
e = employee() 
m = manager()

p.details()
e.details()
m.details()
