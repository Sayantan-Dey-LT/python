def add(num1, num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def mult(num1,num2):
    return num1*num2
def div(num1,num2):
    return num1/num2

while True:
    print("1 - Addition\n2 - Substraction\n3 - Multiplication\n4 - Division\n5 - Exit")
    ch = int(input("Enter your choice:"))
    if ch==1:
        num1 = int(input("Enter Num1:"))
        num2 = int(input("Enter Num2:"))
        print("The sum is:",add(num1,num2))
    elif ch==2:
        num1 = int(input("Enter Num1:"))
        num2 = int(input("Enter Num2:"))
        print("The substraction is:",sub(num1,num2))
    elif ch==3:
        num1 = int(input("Enter Num1:"))
        num2 = int(input("Enter Num2:"))
        print("The multiplication is:",mult(num1,num2))
    elif ch==4:
        num1 = int(input("Enter Num1:"))
        num2 = int(input("Enter Num2:"))
        print("The division is:",div(num1,num2))
    elif ch==5:
        print("Exiting...")
        break
    else:
        print("Invalid input")
