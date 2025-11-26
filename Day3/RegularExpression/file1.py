#Regular Expression
#re module
import re

#search and findall()
#1
'''
match = re.search("ca","Hello World")
print(match.group())
'''
#2
'''
pat = "cat"
f = open("data1.txt")
txt = f.read()
f.close()

match = re.search(pat,txt)

if match:
    print("Data found",match)
else:
    print("Data not found")
'''
#3
'''
#findall()
pat = "Hello"
f = open("data1.txt")
txt = f.read()
f.close()
match = re.findall(pat,txt)
print(match)
'''
#4
'''
pat = "\d\d" #finds patterns for 2digit numbers
f = open("data1.txt")
txt = f.read()
f.close()
match = re.findall(pat,txt)
print(match)
'''

#5
##pat = "\d\d\d-\d\d\d-\d\d\d\d"
pat = "\d{3}-\d{3}-\d{4}"
f = open("data1.txt")
txt = f.read()
f.close()
match = re.findall(pat,txt)
print(match)


