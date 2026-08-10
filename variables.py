Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print (3+3)
6
a=10
print (a)
10
y=30
print (y)
30
z=40
print (z)
40
3=50
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a3=50
print (a3)
50
4a=50
SyntaxError: invalid decimal literal
a0123456789=100
print (0123456789)
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
print (a0123456789)
100
name="manohar"
print(name)
manohar
>>> manohar
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    manohar
NameError: name 'manohar' is not defined
>>> print ("name")
name
>>> city("vijayawada")
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    city("vijayawada")
NameError: name 'city' is not defined
>>> city="vijayawada"
>>> print(city)
vijayawada
>>> _=20
>>> print(_)
20
>>> _b=100
>>> print(_)
20
>>> print(_b)
100
>>> if=30
SyntaxError: invalid syntax
>>> lif=30
>>> print(lif)
30
>>> a=4,b=9
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=4;b=9
>>> print(a+b)
13
>>> a,b=2,3
>>> print(a+b)
5
>>> a,b,c=10
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
>>> a=b=c=10
>>> print(a=b=c)
SyntaxError: invalid syntax
>>> print(a,b,c)
10 10 10
