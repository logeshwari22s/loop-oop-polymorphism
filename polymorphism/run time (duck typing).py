class cat:
    def sound(self):
        print("cat meows")
    
class dog:
    def sound(self):
        print("dog barks")

def make_sound(obj):
    obj.sound()

c = cat()
d = dog()

make_sound(c)
make_sound(d)