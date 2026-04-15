class lipstick:
    def __init__(self,brand,color,price):
       self.brand = brand
       self.color = color
       self.price = price
    
s1 = lipstick("nykaa","chai",500)
s2 = lipstick("mars","nude flirt",250)

print(s1.brand)
print(s1.color)
print(s1.price)
print(s2.brand)
print(s2.color)
print(s2.price)