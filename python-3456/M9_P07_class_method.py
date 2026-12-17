class Students:
    school = 'ABC School'
    def __init__(self , name , age):
        self.name = name 
        self.age = age
    def display(self):
        print("Name : " , self.name)
        print("Name : " , self.name)
    @classmethod
    def hello_dear(cls):
        print("My School is " , cls.school)
    @staticmethod
    def add(a, b):
        return a + b

 

s = Students("Priyank" ,20)
s.display()

s.hello_dear()

res = s.add(13 ,15)

print("Sum is " ,res)


