Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Set data type
# An unordered collection of unique elements

a = {10,20,55,98}
type(a)
<class 'set'>
a
{10, 20, 98, 55}
b = {10,2003,33,2,10,33,234,10}
a
{10, 20, 98, 55}
b
{33, 2, 10, 2003, 234}
#only immutable data types are allowed
#no indexing
#no accessing of elements
#set itself is mutatable
a.add(12)
a
{98, 10, 12, 20, 55}
a.add(98)
a
{98, 10, 12, 20, 55}
a.remove(98)
a
{10, 12, 20, 55}
a.discard(10)
a
{12, 20, 55}
#.remove will through err if the elem is not there
#.discard will not

a
{12, 20, 55}

>>> 
>>> 
>>> ########
>>> a.union(b)
{33, 2, 10, 234, 12, 2003, 20, 55}
>>> a|b
{33, 2, 10, 234, 12, 2003, 20, 55}
>>> a.intersection(b)
set()
>>> a-b
{12, 20, 55}
>>> b-a
{33, 2, 234, 10, 2003}
>>> a.difference(b)
{12, 20, 55}
>>> a^b
{33, 2, 10, 2003, 20, 55, 234, 12}
>>> a.symmetric_difference(b)
{33, 2, 10, 2003, 20, 55, 234, 12}
>>> 
>>> a = {1,2,3,4,5,6,7,8}
>>> b = {4,6,9}
>>> b.issubset(a)
False
