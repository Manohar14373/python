Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a,b,c=2,3,4
print(a,b,c)
2 3 4
>>> a,b,c=2,3,4,5,6,7,8
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a,b,c=2,3,4,5,6,7,8
ValueError: too many values to unpack (expected 3, got 7)
>>> a,b,c=2,3,4
>>> print(a,b,c)
2 3 4
>>> a,b,c=(3,4,5)
>>> print(a,b,c)
3 4 5
>>> first name="manohar"
SyntaxError: invalid syntax
>>> first_name="manohar"
>>> print(first_name)
manohar
>>> firstname="manohar"
>>> print(firstname)
manohar
>>> fname="manohar"
>>> print(fname)
manohar
>>> fname="manohar"
>>> lname="bindu"
>>> print(fname+lname)
manoharbindu
>>> print(fname+" "+lname)
manohar bindu
>>> name="manohar"
>>> print(name)
manohar
>>> Name="bindu"
>>> print(Name)
bindu
>>> NAME="naidu"
>>> print(NAME)
naidu
>>> a=4
>>> print(a)
4
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined
