#Supermarket DB mgnt
'''
1>Extract Data by using regex
2> 
'''
import re
import csv
import os
path = r"C:\Users\Administrator\Desktop\Python\Day4\regex_proj"
list_files = os.listdir(path)
txtfiles= []
for i in list_files:
    if i.endswith("txt"):
        txtfiles.append(i)

print(txtfiles)

for i in txtfiles:
    f = open(i)
    market = f.read()
    f.close()

    ##print(market)

    ##pat= "Product:\s\w+"
    ##pat= """Product:\s\w+
    ##Quantity:\s\d+
    ##CP:\s\d+
    ##SP:\s\d+"""

    pat= r"""Product:\s(\w+)
Quantity:\s(\d+)
CP:\s(\d+)
SP:\s(\d+)"""
    match = re.findall(pat,market)
    ##print(match)

    filename = i.rstrip(".txt") + ".csv"
    f = open(filename,"w",newline="")
    obj = csv.writer(f)
    obj.writerow(["Product","Quantity","CP","SP","Profit"])

    total = 0
    for i in match:
        profit = (int(i[-1])-int(i[-2]))* int(i[-3])
        total = total+profit
        list1 = list(i)
        list1.append(profit)
        obj.writerow(list1)

    obj.writerow(["","","","Total",total])
    f.close()
    print("--Report generated successfully--")

