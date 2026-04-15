class book:
    def __init__(self,price):
        self.price = price

    def __add__(self,other):
        return self.price + other.price
s1 = book(400)
s2 = book(300)
print("total marks:",s1 + s2)
