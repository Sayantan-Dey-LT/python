Python 3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Dictionary Data type
dict1 = {"apple":"RED","Banana":"yellow"}
type(dict1)
<class 'dict'>
#key value pairs
dict1["Banana"]
'yellow'
dict1["yellow"]
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    dict1["yellow"]
KeyError: 'yellow'
dict1["guava"]
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    dict1["guava"]
KeyError: 'guava'
dict1.get("guava")
dict1.get("guava","not fount")
'not fount'
dict1.get("apple","not fount")
'RED'
#Duplicate keys are not allowed
# As a key only immutable data types are allowed

#operations

dict2 = {"name":"Saya", "age":45}
dict2
{'name': 'Saya', 'age': 45}
dict2["age"] = 20
dict2
{'name': 'Saya', 'age': 20}
dict2["phone"] = 97222222
dict2
{'name': 'Saya', 'age': 20, 'phone': 97222222}
a
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a
NameError: name 'a' is not defined
dict2.update(dict1)
dict2
{'name': 'Saya', 'age': 20, 'phone': 97222222, 'apple': 'RED', 'Banana': 'yellow'}
dict2.keys()
dict_keys(['name', 'age', 'phone', 'apple', 'Banana'])
dict2.values()
dict_values(['Saya', 20, 97222222, 'RED', 'yellow'])
dict2.pop("Banana")
'yellow'
dict2
{'name': 'Saya', 'age': 20, 'phone': 97222222, 'apple': 'RED'}
del dict2["apple"]
>>> dict2
{'name': 'Saya', 'age': 20, 'phone': 97222222}
>>> dict2.clear()
>>> dict2
{}
>>> del dict2
>>> dict2
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    dict2
NameError: name 'dict2' is not defined. Did you mean: 'dict1'?
>>> 
>>> 
>>> #zip()
>>> 
>>> list1 = ["name","age","pone"]
>>> list2 = ["Saya", 20 , 9999888000]
>>> 
>>> dict(zip(list1,list2))
{'name': 'Saya', 'age': 20, 'pone': 9999888000}
>>> list(zip(list1,list2))
[('name', 'Saya'), ('age', 20), ('pone', 9999888000)]
>>> tuple(zip(list1,list2))
(('name', 'Saya'), ('age', 20), ('pone', 9999888000))
