#List of people who have taken both the loan
#List of people who have taken only one loan
#List of people who have taken only home loan
#List of people who have taken only car loan
f1 = open("home_loan.txt")
homelist = f1.readlines()
homeset = []
for i in homelist:
    homeset.append(i.rstrip("\n"))
f1.close()

f2 = open("car_loan.txt")
carlist = f2.readlines()
carset = []
for i in carlist:
    carset.append(i.rstrip("\n"))
f2.close()

print("The people with loans are:",set(carset)|set(homeset))
print("The people with both loans are:",set(carset)&set(homeset))
print("The people with only home loans are:",set(homeset)-set(carset))
print("The people with only car loans are:",set(carset)-set(homeset))

