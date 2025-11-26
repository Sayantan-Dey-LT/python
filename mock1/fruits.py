print("Enter fruits. Enter 0 to quit")
fruits = []
while True:
    fruit = input("Enter your fruit:")
    if fruit == "0":
        break
    fruits.append(fruit.strip().lower())

##print(fruits)
countDict = dict()
cleanList = []
for i in fruits:
    if i not in countDict:
        countDict[i] = 1
        cleanList.append(i)
    else:
        countDict[i] = countDict[i]+1
##print(countDict)
##print(cleanList)

print("Counts:",countDict)
print("Clean list (sorted):",sorted(cleanList))
print("Reversed:",sorted(cleanList, reverse=True))
















