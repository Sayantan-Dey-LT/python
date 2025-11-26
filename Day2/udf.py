#user defined functions
#functions that we create ourselves are known as UDF
'''
def func1(): #function header
    print("Hello world")    #function body

func1() #function call
'''
'''

#Function with parameter
def greet(name):
    print(f"Hello {name} Darling")

name = input("Kindly enter your name:")
greet(name)
'''

'''
#Function with return type
def add(x,y):
    #print(f"Hello {name} Darling")
    return x+y
print(add(10,20))
'''
'''
#Default parametes
def add(x=100,y=2000):
    return x+y
print(add(10,20))
print(add(10))

'''
'''
# *args
def func(*args):
    print(args)
func(10,20,"ROhan",True) #creates tuple
func(1,2,33)
'''
'''
# **kwargs
def func(**kwargs):
    print(kwargs)
func(name = 0,ROhan=True) #creates dictionary
'''
import add

result = add.addnum(10,20)
print(result)



