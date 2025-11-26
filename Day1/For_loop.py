#For loop
#1

##list1 = [10,20,30,40,50]
##
##for item in list1:
##    print(item*5)
##print("Loop terminated")

#2

##list1 = [10,20,30,40,50]
##list2 = []
##
##for item in list1:
##    list2.append(item*5)
##print(list2)

#3 : odd even separation
##list1 = [192,23,3234,53,32,23,11,5,332,98]
##even=[]
##odd=[]
##for items in list1:
##    if items%2==0:
##        even.append(items)
##    else:
##        odd.append(items)
##print(even)
##print(odd)

#range(start,stop,step)

##for i in range(10):
##    print(i)
##
##for i in range(100,110):
##    print(i)
##for i in range(100,110,2):
##    print(i)
##for i in range(110,100,-1):
##    print(i)


##list1 = []
##for i in range(1000,1500):
##    if i%7==0:
##        list1.append(i)
##print(list1)
##print(len(list1))


#loops in strings
##str1 = input("Enter a string:")
##v=[]
##c=[]
##
##for i in str1:
##    if i in "aeiouAEIOU":
##        v.append(i)
##    elif i == " ":
##        continue
##    else:
##        c.append(i)
##
##print(v,"Total vowels:",len(v))
##print(c,"Total vowels:",len(c))


##str1 = input("Enter a string:")
##alpha = []
##num = []
##garbage = []
##
##for i in str1:
##    if i.isalpha():
##        alpha.append(i)
##    elif i.isdigit():
##        num.append(i)
##    else:
##        garbage.append(i)
##
##print(alpha)
##print(num)
##print(garbage)



#3
#perc calculator
##sub = int(input("Enter the nummber of subjects:"))
##list1 = []
##for i in range(1, sub+1):
##    marks = int(input("Enter your marks in sub%i:"%i))
##    list1.append(marks)
##
##print(list1)
##percentage = sum(list1)/sub
##print(f"Percentage is: {percentage}")


#4
##n = int(input("Enter the number of elements:"))
##element = []
##for i in range(1, n+1):
##    element.append(int(input("Enter element%i:"%i)))
##print("The second largest element is %i"%element[-2])


#5
##l = int(input("Enter the lower range:"))
##u = int(input("Enter the upper range:"))
##
##list1 = []
##for i in range(l,u+1):
##    tp = (i, i*i)
##    list1.append(tp)
##print(list1)

'''
Write a python program to replace all occurrences of 'a' wit '$' in a string.
--output--
Enter a string: an apple a day keeps doctor away
Modified string: $n $pple $ d$y keeps doctor $w$y
'''

##str1 = input("Enter the string:")
##print(str1.replace('a','$'))

#Default parameters of print()
a = 10
b = 20
c= 30
print(a,b,c,sep=" ")
print(a,b,c,sep="?")
