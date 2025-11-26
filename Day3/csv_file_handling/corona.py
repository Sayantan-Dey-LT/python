#CSV project
#Corona db mgnt
import csv
def addData():
    f = open("corona.csv","a",newline="")
    obj = csv.writer(f)

    cn = input("Enter country name:")
    pc = input("Enter positive cases:")
    rc = input("Enter recovered cases:")
    dc = input("Enter death cases:")

    obj.writerow([cn,pc,rc,dc])
    f.close()
    print("----------Data Added successfully----------")

def printData():
    f = open("corona.csv")
    data = list(csv.reader(f))
    for i in data:
        print(i)
    f.close()
    print("-"*30)
 
while True:
    print("1.Add Data\n2.Show data\n3.Exit")
    ch = int(input("Enter your choice:"))
    if ch ==1:
        addData()
    elif ch==2:
        printData()
    elif ch==3:
        print("Exiting")
        break
    else:
        print("Invalid input")
