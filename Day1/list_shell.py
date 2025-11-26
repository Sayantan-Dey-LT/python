Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#List data type
a = [10,20,30]
type(a)
<class 'list'>
b=[20,3.5,"hello",True]
type(b)
<class 'list'>
c=[10,10,10,20,20,20]
type(c)
<class 'list'>
d= list()
type(d)
<class 'list'>

#list indexinig
a
[10, 20, 30]
a[2]
30
a[1:]
[20, 30]
a[::-1]
[30, 20, 10]
#List is a mutable datatype
a[1] = 69
a
[10, 69, 30]

a[4] = 100
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a[4] = 100
IndexError: list assignment index out of range

a
[10, 69, 30]
a[0,1] = [1,2,3,45,6]
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a[0,1] = [1,2,3,45,6]
TypeError: list indices must be integers or slices, not tuple
a[0:1] = [1,2,3,45,6]
a
[1, 2, 3, 45, 6, 69, 30]
a[1] = ["john","cena"]
a
[1, ['john', 'cena'], 3, 45, 6, 69, 30]
a[1][-1]
'cena'
a[1][-1][0]
'c'
#Built in functions in List
#append an element at the end
list1 = [1,2,3]
list1.append(4)
list1
[1, 2, 3, 4]
#insert(index_num,element)
list1.insert(2,"nilu
             
SyntaxError: unterminated string literal (detected at line 1)
list1.insert(2,"nilu")
             
list1
             
[1, 2, 'nilu', 3, 4]
#extend(): To add one list elements to another
             
list2 = [19,232]
             
list1.extend(list2)
             
list1
             
[1, 2, 'nilu', 3, 4, 19, 232]
#list3 = list1+list2 ---> also can do
             
#remove(element)
             
list1.remove("nilu")
             
list1
             
[1, 2, 3, 4, 19, 232]
#pop(index_number)
             
list1.pop(1)
             
2
list1.pop()
             
232
list1
             
[1, 3, 4, 19]
list1.clear()
             
list1
             
[]


list1 = [1,55,2,32,99]
             
max(list1)
             
99
min(list1)
             
1
sum(list1)
             
189
len(list1)
             
5
list1 = [10,20,10,20,20,10,30]
...              
>>> list1.count(10)
...              
3
>>> list1.count(20)
...              
3
>>> 
>>> #sort
...              
>>> list1.sort()
...              
>>> list1
...              
[10, 10, 10, 20, 20, 20, 30]
>>> #reverse()
...              
>>> list1.reverse()
...              
>>> list1
...              
[30, 20, 20, 20, 10, 10, 10]
>>> 
>>> #index(element)
...              
>>> list1.index(20)
...              
1
