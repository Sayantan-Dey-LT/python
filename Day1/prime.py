flag = False
num = int(input("Enter the number:"))

for i in range(2,num):
    if num%i == 0:
        flag = True

if num==2 or flag ==False:
    print("Prime")
else:
    print("Non-prime")

        
