class   Animal:
    def speak(self):
        print("Animal Makes A Sound")



class Dog(Animal):
    def bark(self):
        print("Dog Barks")



a = Animal()
d = Dog()


d.speak()

d.bark()