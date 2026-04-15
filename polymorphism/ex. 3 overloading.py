class person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    def __add__(self, other):
        return self.first + " " + other.last
    
p1 = person("anisha","merlin")
p2 = person("mudhu","mitha")
print("full name:", p1 + p2)