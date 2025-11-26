#Classes and Objects

#1 class attribute and instance attribute
'''
class Employee:
    hours = 20 #class attribute
    #are common to all the objects of your class

#Create an objects of this class
emp1 = Employee()
emp2 = Employee()
print(emp1.hours)
print(emp2.hours)

#instance attribute : specific to each object of your class
emp1.name = "Sam"
emp2.name = "John"
print(emp1.name)
print(emp2.name)
'''

#Self parameter
'''

class Employee:
    def f1(self):
        print("hello world")

emp1 = Employee()
emp1.f1()
Employee.f1(emp1) #Python's interpretation of above line
#this is why we have to catch self in the function defination

'''
'''
#Instance attribute in a class
class Employee:
    def f1(self):
        self.name = "Sam" #instance attribute
        age = 25
        print(self.name)
        print(age)

    def f2(self):
        print(self.name)
        print(age)

emp1 = Employee()
emp1.f1()
emp1.f2()
'''

#special method __init__()
#dunder methods
#constructor in python
'''
class Employee():
    def __init__(self):  #This will be called automatically during object creation
        self.name = "Sam"
    def f1(self):
        print(self.name)

emp1 = Employee()
emp1.f1()
'''
'''
class Employee:
    def __init__(self,first,last,phone,address):
        self.first = first
        self.last = last
        self.phone = phone
        self.address = address

    def fullname(self):
        return f"{self.first} {self.last}"

    def salesTeam(self):
        return f"{self.fullname()} - {self.address}"
'''

#Types of inheritance
#single inheritance
# A --> B
'''
class A:
    def f1(self):
        print("F1 form class A")
class B(A):
    def f2(self):
        print("F2 from class B")

b = B()
b.f2()
b.f1()
'''

#Multilevel inheritance
# A --> B --> C
'''
class A:
    def f1(self):
        print("f1 from class A")
class B(A):
    def f2(self):
        print("f2 from class B")

class C(B):
    def f3(self):
        print("f3 from class C")

c = C()
c.f3()
c.f2()
c.f1()
'''

#Multiple inheritance
# A --> C <-- B
'''
class A:
    def f1(self):
        print("f1 from class A")
class B:
    def f2(self):
        print("f2 from class B")

class C(A,B):
    def f3(self):
        print("f3 from class C")

c = C()
c.f3()
c.f2()
c.f1()
'''

class Employee:
    def __init__(self,first,last,phone,address,salary):
        self.first = first
        self.last = last
        self.phone = phone
        self.address = address
        self.salary = salary

    def fullname(self):
        return f"{self.first} {self.last}"

    def salesTeam(self):
        return f"{self.fullname()} - {self.address}"
    def __str__(self):
        return "This is called sting representation of the class"
    def __len__(self):
        return len(self.fullname())
    def __add__(self, other):
        return self.salary + other.salary


emp1 = Employee("Sayantan","Dey",7908,"BQA",25)
emp2 = Employee("Hey", "Me", 2224, "HWH", 33)
print(emp1) #This calls for __str__() method
print(len(emp2)) #calls for __len__() method
print(emp1+emp2) #calls for __add__() method





