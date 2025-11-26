#Write a python program to find the sum of natural numbers

num = int(input("Enter the limit:"))
sum = 0
for i in range(1,num+1):
    sum+=i
print(f"The sum of natural numbers upto {num} is {sum}")
