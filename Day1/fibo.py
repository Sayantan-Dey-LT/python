
num = int(input())

a, b = 0, 1
if num <= 0:
    print("Please enter a positive integer")
elif num == 1:
    print(a)
else:
    count = 0
    while count < num:
        print(a, end=" ")
        nth = a+b
        a=b
        b=nth
        count+=1
