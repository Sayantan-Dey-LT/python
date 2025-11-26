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
'''
f = open("grades.csv","w",newline="")
obj = csv.writer(f)
obj.writerow(["Alice","Math",88])
obj.writerow(["Bob","Science",75])
obj.writerow(["Charlie","Math",92])
obj.writerow(["Alice","Science",85])
obj.writerow(["Bob","Math",78])
obj.writerow(["Charlie","Science",91])
f.close()
'''

f = open("grades.csv")
data = list(csv.reader(f))
f.close()

alice = 0
bob = 0
charlie = 0
for i in range(0,len(data)):
    if data[i][0] == "Alice":
        alice += int(data[i][2])
    elif data[i][0] == "Bob":
        bob+= int(data[i][2])
    elif data[i][0] == "Charlie":
        charlie+=int(data[i][2])

print(f"Avg of Alice is : {alice/2}")
print(f"Avg of Bob is : {bob/2}")
print(f"Avg of Charlie is : {charlie/2}")

if alice>=bob and alice>=charlie:
    print("Alice got the highest score")
elif bob>=alice and bob>=charlie:
    print("Bob got the higheset score")
else:
    print("charlie got the highest score")





 

