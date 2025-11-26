#Bank application
accNo = 150
BankDB = {}
def createUser():
    name = input("Enter your name:")
    age = input("Enter your age:")
    phone = input("Enter your phone:")
    password = input("Create your password")
    BankDB[phone+age] = {"Name":name,"Age":age,"Phone":phone,"Amount":0,"Password":password}
    return
def exitingUser():
    acc = input("Enter your account number:")
    if acc in BankDB:
        account = BankDB[acc]
        pass1 = input("Enter your password:")
        if pass1 != account["Password"]:
            print("Wrong Password...Cancelling Transaction....")
        else:
            print("1 - Check Bal\n2 - WithDraw\n3 - Deposite\n4 - exit")
            ch2 = int(input("Enter your choice:"))
            if ch2 == 1:
                print("Your balence is:",account["Amount"])
            elif ch2==2:
                wd = int(input("Enter the amount:"))
                if(wd>account["Amount"]):
                    print("Insufficient Balence")
                else:
                    BankDB[acc]["Amount"] = BankDB[acc]["Amount"]-wd
                    print(f"Amount {wd} withdrawn successfully")
                    print("Updated Balence:", BankDB[acc]["Amount"])
            elif ch2==3:
                dp = int(input("Enter the amount:"))
                BankDB[acc]["Amount"] = BankDB[acc]["Amount"]+dp
                print(f"Amount {dp} deposited successfully")
                print("Updated Balence:", BankDB[acc]["Amount"])
            elif ch2 == 4:
                print("Cancelling Transaction....")
                return
            else:
                print("Invalid choice")
    else:
        print("Invalid Account Number")
    
while True:
    print("1 - For Account creation\n2 - Bank transaction\n3 - Exit")
    ch = int(input("Enter the choice:"))
    if ch==1:
        createUser()
    elif ch==2:
        exitingUser()
    elif ch==3:
        print("Thank you... Visit Again...!!!")
        break
    else:
        print("Invalid choice, Try again")
    
