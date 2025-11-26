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
#csv file handling
#comma seperated value
'''
import csv

#write data to the csv file

f = open("source.csv","w",newline="")
obj = csv.writer(f)
obj.writerow(["sam","sam@email.com"])
obj.writerow(["john","john@email.com"])
obj.writerow(["raj","raj@email.com"])
f.close()

#read data from csv file
f = open("source.csv")
data = list(csv.reader(f))
print(data)
f.close()
'''

