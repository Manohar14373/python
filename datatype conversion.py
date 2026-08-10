Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype conversions
#int(6)
#int
int(6)
6
int(4.5)
4
int("python")
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int("python")
ValueError: invalid literal for int() with base 10: 'python'
int(3+4j)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    int(3+4j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#flo
float(6)
6.0
float(4.5)
4.5
flaot("python")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    flaot("python")
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float(4+9j)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    float(4+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
flaot(True)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    flaot(True)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float(False)
0.0
#string
stri(6)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    stri(6)
NameError: name 'stri' is not defined. Did you mean: 'str'?
>>> str(6)
'6'
>>> str(5.6)
'5.6'
>>> str("python)
...     
SyntaxError: unterminated string literal (detected at line 1)
>>> str("python")
...     
'python'
>>> str(4+9j)
...     
'(4+9j)'
>>> str(True)
...     
'True'
>>> str(False)
...     
'False'
>>> #bool
...     
>>> bool(6)
...     
True
>>> bool(4.5)
...     
True
>>> bool("python")
...     
True
>>> bool(4+7j)
...     
True
>>> bool(True)
...     
True
>>> bool(False)
...     
False

        
        
        
        
