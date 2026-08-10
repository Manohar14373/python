+Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list()
a=[2,2.5,"manohar",6+9j,True,False]
print(a)
[2, 2.5, 'manohar', (6+9j), True, False]
type(a)
<class 'list'>
b=5
type(b)
<class 'int'>
c=[4]
type(c)
<class 'list'>
#information()
a=["python","java","c","c++']
   
SyntaxError: unterminated string literal (detected at line 1)
a=["python","java","c","c++"]
   
a.append("dsa")
   
a
   
['python', 'java', 'c', 'c++', 'dsa']
a.append("ml","ds")
   
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.append("ml","ds")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ml","ds"])
   
a
   
['python', 'java', 'c', 'c++', 'dsa', ['ml', 'ds']]
#extend()
   
a=["ml","al","ds"]
   
a.extend(["c","c++","python"])
   
a
   
['ml', 'al', 'ds', 'c', 'c++', 'python']
#insert()
   
b=["java","python"]
   
b.insert(1,"manohar")
   
b
   
['java', 'manohar', 'python']
#index()
   
a=["black","pink","blue","red"]
   
a.index("pink")
   
1
a.copy()
   
['black', 'pink', 'blue', 'red']
b=a.copy()
   
b
   
['black', 'pink', 'blue', 'red']
b.count()
   
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    b.count()
TypeError: list.count() takes exactly one argument (0 given)
b.count("blue")
   
1
#sort()
   
a=["banana","apple","mango","grapes"]
   
a.sort()
   
a
   
['apple', 'banana', 'grapes', 'mango']
b=[6,7,8,5,3,4,2,1,0]
   
b.sort()
   
b
   
[0, 1, 2, 3, 4, 5, 6, 7, 8]
#reverse()
   
a=[7,8,9,10,12,13,40,50,100]
   
a.reverse()
   
a
   
[100, 50, 40, 13, 12, 10, 9, 8, 7]
b=["bindu","manohar","uma","sirisha"]
   
b.reverse()
   
b
   
['sirisha', 'uma', 'manohar', 'bindu']
>>> #pop()
...    
>>> a=["c","c++","ml","ai"]
...    
>>> a.pop()
...    
'ai'
>>> a
...    
['c', 'c++', 'ml']
>>> a.pop(1)
...    
'c++'
>>> a
...    
['c', 'ml']
>>> #remove()
...    
>>> a.remove("ml")
...    
>>> a
...    
['c']
>>> #examples
...    
>>> a=["manohar","bindu","manasa","sirisha"]
...    
>>> len(a)
...    
4
>>> b="bindu"
...    
>>> len(b)
...    
5
>>> c=["bindu"]
...    
>>> len(c)
...    
1
>>> a.clear()
...    
>>> a
...    
[]
