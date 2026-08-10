Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict()
a={"name:pooja","city":"vja"}
SyntaxError: invalid syntax
a={"name":"pooja","city":"vja"}
print(a)
{'name': 'pooja', 'city': 'vja'}
type(a)
<class 'dict'>
b={5,6,7,8,9,"name"}
type(b)
<class 'set'>
a={"name":"manohar","mailid":"manohar@naidu.com","mobileno":9550248966}
print(a)
{'name': 'manohar', 'mailid': 'manohar@naidu.com', 'mobileno': 9550248966}
a.keys()
dict_keys(['name', 'mailid', 'mobileno'])
a.values()
dict_values(['manohar', 'manohar@naidu.com', 9550248966])
a.items()
dict_items([('name', 'manohar'), ('mailid', 'manohar@naidu.com'), ('mobileno', 9550248966)])
a={"course":"python","institute":"codegnan"}
a.update({"name":"pooja"})
a
{'course': 'python', 'institute': 'codegnan', 'name': 'pooja'}
a.update({"year":2026},{"month":7})
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.update({"year":2026},{"month":7})
TypeError: update expected at most 1 argument, got 2
a.update({"year":2026,"month":7})
a
{'course': 'python', 'institute': 'codegnan', 'name': 'pooja', 'year': 2026, 'month': 7}
#set default()
a={"year":2026,"month":'july"}
   
SyntaxError: unterminated string literal (detected at line 1)
a={"year":226,"months":"july"}
   
a.setdefault("date",2)
   
2
a
   
{'year': 226, 'months': 'july', 'date': 2}
a={"time":12,"hour":1,"min":3}
   
a.pop()
   
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("time")
   
12
a.popitem()
   
('min', 3)
a
   
{'hour': 1}
a={"college":"urce","branch":"cse"}
   
a.get("college")
   
'urce'
a["branch"]
   
'cse'
>>> a
...    
{'college': 'urce', 'branch': 'cse'}
>>> a.get("cse")
...    
>>> a
...    
{'college': 'urce', 'branch': 'cse'}
>>> a["cse"]
...    
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a["cse"]
KeyError: 'cse'
>>> a={"hour":12,"min":3,"sec":60}
...    
>>> a.copy()
...    
{'hour': 12, 'min': 3, 'sec': 60}
>>> a
...    
{'hour': 12, 'min': 3, 'sec': 60}
>>> a.clear()
...    
>>> a
...    
{}
>>> b={}
...    
>>> b.update({"name":"bindu"})
...    
>>> b
...    
{'name': 'bindu'}
>>> a={"name":"mnohar","city":"vja","name":"manohar"}
...    
>>> print(a)
...    
{'name': 'manohar', 'city': 'vja'}
>>> a={"name":"manohar","city":"vja","name":"bindu"}
...    
>>> print(a)
...    
{'name': 'bindu', 'city': 'vja'}
>>> a={"name":"manohar","city":"vja","name2":"bindu"}
...    
print(a)
   
{'name': 'manohar', 'city': 'vja', 'name2': 'bindu'}
a={"idnos":[10,20,30],"names":["manohar","bindu","sirisha"],"marks":[60,70,80]}
   
print(a)
   
{'idnos': [10, 20, 30], 'names': ['manohar', 'bindu', 'sirisha'], 'marks': [60, 70, 80]}
type(a)
   
<class 'dict'>
a.keys()
   
dict_keys(['idnos', 'names', 'marks'])
a.values()
   
dict_values([[10, 20, 30], ['manohar', 'bindu', 'sirisha'], [60, 70, 80]])
a.items()
   
dict_items([('idnos', [10, 20, 30]), ('names', ['manohar', 'bindu', 'sirisha']), ('marks', [60, 70, 80])])
