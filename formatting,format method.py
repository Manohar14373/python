Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #formatting
>>> a=4
>>> b=8
>>> print(a+b)
12
>>> print("the sum is",a+b)
the sum is 12
>>> x="vija"
>>> print("city is",x)
city is vija
>>> #formate method
>>> #formate method
>>> #formate method
>>> a="motu"
>>> b="patlu"
>>> print("hello",a+b)
hello motupatlu
>>> print("hello {}{}".format())
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    print("hello {}{}".format())
IndexError: Replacement index 0 out of range for positional args tuple
>>> print("hello {}{}".format(a+b))
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    print("hello {}{}".format(a+b))
IndexError: Replacement index 1 out of range for positional args tuple
>>> print("hello {}{},format(a+b)")
hello {}{},format(a+b)
>>> #fstring()
>>> a="sita"
>>> 
>>> b="ram"
