Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=4
b=6
print(a+b)
10
print(a-b)
-2
print(a*b)
24
print(a//b)
0
print(a/b)
0.6666666666666666
print(a**b)
4096
print(a%b)
4
#assignment
a=2
b=4
a+b
6
a+=b
a
6
print(a)
6
a-=4
a
2
a*=6
a
12
a//=3
a
4
a/=2
a
2.0
a**=4
a
16.0
a%=3
a
1.0
a=2
b=6
b+a
8
b+=3
b
9
b-=4
b
5
b*=4
b
20
b//=6
b
3
b/=3
b
1.0
b**=5
b
1.0
b%=4
b
1.0
#comparision
a=4
b=9
a<b
True
b.a
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    b.a
AttributeError: 'int' object has no attribute 'a'
b>a
True
a>b
False
b<a
False
a!=b
True
b!=a
True
a==b
False
b==a
False
a<=b
True
>>> b>=a
True
>>> b<=a
False
>>> #logical
>>> a=3
>>> b=6
>>> a<b and b>a
True
>>> a<=b and b>=a
True
>>> a!=b and b!=a
True
>>> a<b or b>a
True
>>> a<=b or b>=a
True
>>> a!=b or b!=a
True
>>> not true
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> not True
False
>>> not False
True
>>> #identity
>>> a=4
>>> type(a) is int
True
>>> type(b) is not int
False
>>> b=5.6
>>> type(b) is str
False
>>> type(b) is not str
True
