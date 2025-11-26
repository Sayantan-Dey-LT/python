Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
print("Helllo")
Helllo
a = 183
type(a)
<class 'int'>
name = "saya"
type(name)
<class 'str'>


#Rules of writing variable names
#Can start --> a-z , A-Z , _
#Cannot start --> 0-9
abb = 10
_aad = 10
9aja = 10
SyntaxError: invalid decimal literal



#keywords are not allowed as a variable name
import keyword
keyword.kwlist
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
#All the keywords


a,b = 10,29
a
10
b
29

a = 1,2,3,4
a
(1, 2, 3, 4)
type(a)
<class 'tuple'>


#Arithmatic operators
5+1
6
4-2
2
3*2
6
5/2
2.5
5%2
1
5//2
2
>>> # // is floor division
>>> 2**5
32
>>> 
>>> 
>>> #Strings in python
>>> a = "Nilu"
>>> type(a)
<class 'str'>
>>> b = "Hello"
>>> 
>>> #Arithmatic operators with strings + , *
>>> a+b
'NiluHello'
>>> b*5
'HelloHelloHelloHelloHello'
>>> a-b
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    a-b
TypeError: unsupported operand type(s) for -: 'str' and 'str'
