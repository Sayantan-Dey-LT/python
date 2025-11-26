#csv file handling
#comma seperated value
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
