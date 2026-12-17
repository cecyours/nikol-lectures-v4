class Person:
    def __init__(self , name, city):
        self.name = name 
        self.city = city 

    def __del__(self):
        print("memory Cleared")

p = Person('vishal' , 'ahm')

p3 = Person("priyank" , 'rj')

print(p.name)
print(p3.city)

