Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a="data science"
>>> a[::1]
'data science'
>>> a[::2]
'dt cec'
>>> a[::3]
'dacn'
>>> a="cloud computing"
>>> a[::5]
'c u'
>>> a[::8]
'cm'
>>> a[::4]
'cdmi'
>>> a="machine learning"
>>> a[3:14:2]
'hn eri'
>>> a[5::15:4]
SyntaxError: invalid syntax
>>> a[5:15:4]
'nei'
>>> a[2:12:3]
'cnlr'
>>> #negative
>>> a="python course"
>>> a[-1:-10:-2]
'ero o'
>>> a[-3:-13:-4]
'r t'
>>> a[-5:-11:-3]
'on'
>>> a[-5:]
'ourse'
>>> a[:-4]
'python co'
>>> a=:koteswararao"
SyntaxError: unterminated string literal (detected at line 1)
>>> a="koteswararao"
>>> a[-4:]
'arao'
>>> a[:-3]
'koteswara'
>>> a[6:]
'ararao'
>>> a[:10]
'koteswarar'
