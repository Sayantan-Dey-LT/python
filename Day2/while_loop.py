#while loop

#print numbers for 1 to 10
'''
#1

n=1
while n<=10:
    print(n)
    n = n+1
'''

#2
#simple calculator program
##while True:
##    print("1 Addition")
##    print("2 Substraction")
##    print("3 Multiplication")
##    print("4 Exit")
##    ch = int(input("Enter your choice:"))
##
##    if ch==1:
##        n1=int(input("Enter number1:"))
##        n2=int(input("Enter number2:"))
##        print("Addition:",n1+n2)
##    elif ch==2:
##        n1=int(input("Enter number1:"))
##        n2=int(input("Enter number2:"))
##        print("Substration:",n1-n2)
##    elif ch==3:
##        n1=int(input("Enter number1:"))
##        n2=int(input("Enter number2:"))
##        print("Multiplication:",n1*n2)
##    elif ch==4:
##        print("Exiting...!!!")
##        break
##    else:
##        print("Invalid choice")
##        


#3 simple db project

name = []
phone = []
address = []


while True:
    print("1. Add Data \n2.Show Data \n3.Delete Data\n4.Exit")
    ch = int(input("Enter choice:"))

    if ch==1:
        name.append(input("Enter name:"))
        phone.append(input("Enter phone:"))
        address.append(input("Enter address:"))
        print("--Data added Succesfully -----")
    elif ch==2:
        n = input("Enter your name to extract your details:")
        if n in name:
            print("Data found..... ^_^ ")
            index = name.index(n)
            print("Name:",name[index])
            print("Phone:",phone[index])
            print("Address:",address[index])
            print("-"*20)
        else:
            print("Data not found..... '__'")
    elif ch==3:
        n = input("Enter the name of the holder: ")
        if n in name:
            index = name.index(n)
            name.pop(index)
            phone.pop(index)
            address.pop(index)
            print("Data Deleted successfully")
        else:
            print("Data not found..... '__'")
    elif ch==4:
        print("Exiting, Bye .....")
        break
    else:
        print("Invalid choice")
        
