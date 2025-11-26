import os
filepath = input("Enter path to .txt file: ")
##print(os.getcwd())
##print(f"{os.getcwd()}\{filepath}")
try:
    f = open(filepath)
    data = f.readlines()
    f.close()
##    print(data)
    cleanData = []
    for lines in data:
        line = lines.strip()
        cleanData.append(line.split(","))
##    print(cleanData)
    categoryIndex = cleanData[0].index("Category")
    uniqueCategories = set()
    for i in range(1,len(cleanData)):
        uniqueCategories.add(cleanData[i][categoryIndex])
##    print(uniqueCategories)
    print("Unique Categories:")
    for cat in uniqueCategories:
        print(cat)
        
except FileNotFoundError:
    print("Filename or path is incorrect, try again")
