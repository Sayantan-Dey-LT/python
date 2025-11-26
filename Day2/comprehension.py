#Comprehension
#1
##list1 = [1,24,44,56,43]
##list2 = []
##for i in list1:
##    list2.append(i*5)
##print(list2)

#LC
##list1 = [1,24,44,56,43]
##list2 = [i*5 for i in list1]
##print(list2)
###
##even = [i for i in range(1,11) if i%2==0]
##print(even)
##
###squares
##squares = {i:i**2 for i in range(1,11)}


##n = int(input("Enter a number:"))
##for i in range(1,11):
##    print(f"{n} x {i} = {n*i}")

##str1 = input("Write sommething:")
##lower = 0
##upper = 0
##for i in range(0,len(str1)):
##    if str1[i].islower():
##        lower = lower+1
##    elif str1[i].isupper():
##        upper = upper+1
##print(f"Total Upper: {upper}")
##print(f"Total Lower: {lower}")

##str1 = input("Write sommething:")
##if str1[0].isalpha() and str1[-1].isdigit():
##    print("Valid")
##else:
##    print("Invalid")



##list1 = [100,200,"Hello","python",150,287,"Java"]
##stringcount =0
##intcount = 0
##for i in range(0,len(list1)):
##    if type(list1[i]) == str:
##        stringcount = stringcount+1
##    elif type(list1[i]) == int:
##        intcount = intcount+1
##print(f"Strigs = {stringcount} and Integers = {intcount}")


##files = ["a.pdf","b.jpg","c.txt"]
##pdffiles = []
##jpgfiles = []
##txtfiles = []
##
##for i in range(0,len(files)):
##    if(files[i].endswith("jpg")):
##       jpgfiles.append(files[i])
##    elif(files[i].endswith("pdf")):
##       pdffiles.append(files[i])
##    elif(files[i].endswith("txt")):
##       txtfiles.append(files[i])
##    else:
##        continue
##print(jpgfiles)
##print(pdffiles)
##print(txtfiles)

def fact(n):
    if n<0:
        return -1
    elif n==0 or n==1:
        return 1
    return n*fact(n-1)
        
num = int(input("Enter the number:"))
print(fact(num))
