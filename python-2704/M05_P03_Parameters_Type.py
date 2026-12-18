# Variable Length Peramter
def add_numbers(*args):
    total  = 0
    for x in args:
        total+= x
    print("Total is" , total)
add_numbers(2 ,3 ,4 ,6 ,11 , 14  , 15 , 19 , 10)



# Keyword Peramter 
def student(name , age):
    print(f'hello my name is {name} and my age is {age}')


student(age=22 , name='shrey')





# Default Parameter 

def greet(name="Guest"):
    print("Hello " , name)


greet("Shrey")

greet()

greet("Vishal")



