Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="machilipatnam"
a[3:9:2]
'hlp'
a[4:10:3]
'ip'
a[3:]
'hilipatnam'
a[:4]
'mach'
a="manohar"
a[-1:-6:-2]
'rhn'
a="what are you doing"
>>> a[-2:-16:-3]
'ndoe '
>>> a[-11:-14]
''
>>> a[-13:-10]
'are'
>>> a[-5]
'd'
>>> a[-5:]
'doing'
>>> a[-9:-6]
'you'
>>> a[-18:-14]
'what'
>>> a[::-1]
'gniod uoy era tahw'
>>> a[-1::]
'g'
>>> a="manohar"
>>> a[::2]
'mnhr'
>>>  a="my name is chinnu"
...  
SyntaxError: unexpected indent
>>> a="my name is chinnu"
>>> a[::2]
'm aei hnu'
>>> a[::4]
'maihu'
>>> a[3:14:2]
'nm sci'
>>> a[6:12:3]
'es'
>>> a[6:]
'e is chinnu'
>>> a[:12]
'my name is c'
>>> a[3:7]
'name'
