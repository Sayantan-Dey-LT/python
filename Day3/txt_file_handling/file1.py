#txt file handling

#open a file
#read or write
#close the file
'''
#1
f = open("source.txt","r")
##print(f.read())
print(f.read(5))
f.close()
'''
'''
#readlines() : returns a list of each line
f = open("source.txt")
print(f.readlines()) #by default this will open the file in read mode
f.close

'''
'''
str1 = "       hello world*********"
print(str1.strip()) #remove empty spaces from front and end
print(str1.lstrip()) #remove empty spaces from left
print(str1.rstrip("*")) #remove all * from right
'''

#write data
#w and a mode: both mode will create a new file if the file doesnot exits
#w : overwrite
#a : append data

'''
#1
f = open("source.txt","w")
f.write("Hello Sayantan")
f.close()
'''
'''
#2
f = open("source.txt","a")
f.write("Hello Sayantan again")
f.close()
'''
'''
#3
f = open("abc.txt","w")
f.write("File created using python")
f.close()
'''

#Practice program
def readdata():
    f = open("source.txt")
    str1 = f.read()
    f.close()
    return str1
'''
#count vowels and consonents
var = readdata()
countV = 0
countC = 0
for i in var:
    if i.isalpha():
        if i in "aeiouAEIOU":
            countV += 1
        else:
            countC += 1
print(f"Total Vowels: {countV}")
print(f"Total consonents: {countC}")
print("\n".isalpha())
'''
'''
#count upper and lower case
var = readdata()
countU = 0
countL = 0
for i in var:
    if i.isalpha():
        if i.isupper():
            countU += 1
        else:
            countL += 1
print(f"Total Upper: {countU}")
print(f"Total Lower: {countL}")
'''
'''
var = readdata()
count = 0
for i in var:
    if i in string.punctuation:
        count+= 1
print(f"Total Punctuation: {count}")
'''
#Read form one file and full capitalize and paste in another file
f = open("source.txt")
str1 = f.read()
f.close()

str2 = str1.upper()

f1 = open("new.txt","w")
f1.write(str2)
f1.close()
f1 = open("new.txt")
print(f1.read())
f1.close()




