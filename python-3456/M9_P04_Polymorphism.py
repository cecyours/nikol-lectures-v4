class Bird:
    def sound(self):
        print("Birds Makes a Sound")

class Sparrow(Bird):
    def sound(self):
        print("Sparrow Chirps")

class Crow(Bird):
    def sound(self):
        print("Crow Craws")




ab = Crow()
ab.sound()
sp = Sparrow()




