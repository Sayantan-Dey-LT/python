#Exception Handling

#1
'''
try:
    n1 = int(input("Enter num1:"))
    n2 = int(input("Enter num2:"))
    result = n1/n2
    print(result)
except ZeroDivisionError:
    print("You cannot divide a number by zero")
except ValueError:
    print("Invalid input")
'''

#2
'''
try:
    n1 = int(input("Enter num1:"))
    n2 = int(input("Enter num2:"))
    result = n1/n2
    print(result)
except:
    print("Error")
'''
#3
'''
try:
    n1 = int(input("Enter num1:"))
    n2 = int(input("Enter num2:"))
    result = n1/n2
    print(result)
except Exception as e:
    print(e)
'''

#4
#guess the number
#raise keyword --> to raise an error
#guess the number game program
class SmallError(Exception):
    pass
class LargeError(Exception):
    pass
import random
number = random.randint(1,100)
count = 0
while True:
    num = int(input("Guess the number:"))
    count += 1
    try:
        if num<number:
            raise SmallError
        elif num>number:
            raise LargeError
        else:
            break
    except SmallError:
        print("Your number is small")
    except LargeError:
        print("Your number is large")

print(f"Congratulations, your score is {count}")



