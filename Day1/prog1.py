a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
result = a+b

##part 1
##print("The sum of a and b is",result)
##print("The sum of",a,"and",b,"is",result)


##comment --> alt + 3
##uncommnent --> alt + 4

#part 2
print("the sum of %i and %i is %i"%(a,b,result))
#%i --> int
#%f --> float
#%s --> str

#part 3
print(f"The sum of {a} and {b} is {result}")

##part 4
print("The sum of {} and {} is {}".format(a,b,result))
