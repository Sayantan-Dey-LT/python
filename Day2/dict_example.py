#Dictionary examples

#1
##squares={}
##for i in range(1,11):
##    squares[i] = i*i
##print(squares)


#2
#Student db management

database = {}

while True:
    print("1 - Add student\n2 - Check result\n3 - exit")
    ch = int(input("Enter your choice:"))

    if ch==1:
        name = input("Enter the name:")
        numList = []
        numList.append(int(input("Enter marks of Subject1:")))
        numList.append(int(input("Enter marks of Subject2:")))
        numList.append(int(input("Enter marks of Subject3:")))
        database[name] = numList
    elif ch==2:
        name = input("Enter the name:")
        if name in database:
            print("Data Found... ^_^")
            print(f"The numbers in all the subjects are {database[name]}")
        else:
            print("Data not found")
    elif ch==3:
        print("Exiting........")
        break
    else:
        print("Invalid input, try again")
