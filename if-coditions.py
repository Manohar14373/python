 #conditions
#if-condition by using comparision operators
#<,>,<=,>=,!=,==

'''a=10
b=20
if a<b:
    print("true")'''


'''a=10
b=20
if a>b:
    print("true")'''


'''a=10
b=20
if a<=b:
    print("less")'''

'''a=12
b=15
if a>=b:
    print("true")'''
   
'''a=10
b=10
if a==b:
    print("true")'''

'''a="python"
if a=="python":
    print("match")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")'''

'''a=int(input("value of a:"))
if a>50:
     print("true")'''


#if-conditions by using logical operators
#and,or,not
'''a=3
b=6
if a<b and b>a:
    print("true")'''

'''a=4
b=7
if a<=b and b>=a:
    print("true")'''

'''a=4
b=7
if a!=b and b==a:
    print("true")'''

'''a=2
b=4
if a<b or b>a:
    print("true")'''

'''a=14
b=16
if a<=b or b>=a:
    print("true")'''

'''a=3
b=6
if a!=b or a==b:
    print("true")'''

'''a=5
b=7
if not a<b:
    print("true")'''

'''a=3
b=6
if not a<b and b>a:
    print("true")'''

'''a=3
b=6
if not a<b or b>a:
    print("true")'''

#if-condition by using identify operators
#is,is not

'''a=4
if type(a) is int:
    print("is is int")'''

'''a=4
if type(a) is not int:
    print("is is int")'''

'''a=2
if type(a) is float:
    print("is is float")'''

'''a=4
if type(a) is not float:
    print("is is float")'''

'''a=5
if type(a) is "string":
    print("is is string")'''

'''a=4
if type(a) is not "string":
    print("is is string")'''
'''a=4
if type(a) is complex:
    print("is is complex")'''

'''a=6
if type(a) is not complex:
    print("is is complex")'''

'''a=5
if type(a) is bool:
    print("is is bool")'''

'''a=6
if type(a) is not bool:
    print("is is bool")'''


#if-condition by using membership operators
'''a=2,3,4,5,6,7,8
if 8 in a:
    print("true")'''

'''a=2,3,4,5,6,7,8
if 20 not in a:
    print("true")'''

'''a=int(input("a value"))
if 30 in a:
    print("true")'''#error

'''a=2,3,4,5,6,7,8,9,10
b=int(input("value"))
if b in a:
    print("true")'''

#if-else condition by using comparision operators
'''a=4
b=8
if a<b:
    print("less")
else:
    print("false")'''

'''a=4
b=8
if a>b:
    print("less")
else:
    print("true")'''

'''a=4
b=5
if a<=b:
    print("less")
else:
    print("false")'''

'''a=5
b=4
if a>=b:
    print("less")
else:
    print("true")'''


'''a=2
b=4
if a!=b:
    print("less")
else:
    print("true")'''

'''a=4
b=6
if a==b:
    print("less")
else:
    print("false")'''

#if-else condition by using logical operators
'''a=3
b=6
if a<b and b>a:
   print("less")
else:
    print("true")'''

'''a=4
b=6
if a<=b and b>=a:
    print("less")
else:
    print("true")'''

'''a=2
b=6
if a!=b and b==a:
    print("less")
else:
    print("false")'''

'''a=4
b=8
if a<b or b>a:
    print("less")
else:
    print("true")'''

'''a=2
b=4
if a<=b or b>=a:
    print("high")
else:
    print("true")'''


'''a=6
b=10
if a!=b or b==a:
    print("high")
else:
    print("false")'''

'''a=3
b=1
if not a<b:
    print("less")
else:
    print("true")'''

'''a=3
b=2
if not a<b and b>a:
    print("less")
else:
    print("false")'''

'''a=4
b=2
if not a<b or b>a:
    print("less")
else:
    print("true")'''

#if-else condition by using identify operators
#is,is not
'''a=3
if type(a) is int:
    print("is is int")
else:
    print("true")'''


'''a=4
if type(a) is not int:
    print("is is int")
else:
    print("true")'''

'''a=6
if type(a) is float:
    print("is is float")
else:
    print("false")'''

'''a=8
if type(a) is not float:
    print("is is float")
else:
    print("true")'''

'''a=5
if type(a) is "string":
    print("is is string")
else:
    print("false")'''

'''a=6
if type(a) is not "string":
    print("is is string")
else:
    print("true")'''

'''a=7
if type(a) is complex:
    print("is is complex")
else:
    print("flase")'''

'''a=10
if type(a) is not complex:
    print("is is complex")
else:
    print("true")'''

'''a=9
if type(a) is bool:
    print("is is bool")
else:
    print("false")'''
'''a=3
if type(a) is not bool:
    print("is is bool")
else:
    print("true")'''

#if-else condition by using membership operators
'''a=4,5,6,7,8,9,10
if 6 in a:
    print("true")
else:
    print("false")'''

'''a=1,2,3,4,5,6,7,8,9
if 6 not in a:
    print("true")
else:
    print("false")'''

'''a=2,3,4,5,6,7
b=int(input("value"))
if b in a:
    print("true")
else:
    print("false")'''

'''a=2,3,4,5,6,7,8,9
b=float(input("value"))
if b in a:
    print("false")
else:
    print("true")'''


#if-elif-else:

'''a=4
b=6
if a<b:
    print("less")
elif b>a:
    print("greater")'''

'''a=4
b=6
if a==b:
    print("less")
elif b<a:
    print("greater")
elif a!=b:
    print("not equal")'''

'''a=4
b=6
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''

'''a=4
b=6
if a==b:
    print("less")
elif b<a:
    print("greater")
else:
    print("true")'''


#if-elif-else condition by using logical operators:
'''a=4
b=6
if a<b and b>a:
    print("less")
elif a>b and b<a:
    print("true")
else:
    print("greater")'''

'''a=4
b=6
if a<=b and b>=a:
    print("greater")
elif b>=a and a<=b:
    print("true")
else:
    print("less")'''

'''a=4
b=6
if a!=b and b==a:
    print("true")
elif a==b and b!=a:
    print("greater")
else:
    print("error")'''



'''a=4
b=6
if a<b or b>a:
    print("less")
elif a>b or b<a:
    print("true")
else:
    print("greater")'''



'''a=4
b=6
if a<=b or b>=a:
    print("greater")
elif b>=a or a<=b:
    print("true")
else:
    print("less")'''


'''a=4
b=6
if a!=b or b==a:
    print("true")
elif a==b or b!=a:
    print("greater")
else:
    print("error")'''

'''a=4
b=6
if a<b and b>a:
    print("less")
elif a!=b or b==a:
    print("greater")
elif not b>a:
    print("true")
else:
    print("false")'''

#if-elif-else condition by using identify operators:

'''a=4
if type(a) is int:
    print("is is int")
elif type(a) is not int:
    print("false")'''

'''a=4
if type(a) is float:
    print("is is float")
elif type(a) is not float:
    print("false")'''


'''a=4
if type(a) is "string":
    print("is is string")
elif type(a) is not "string":
    print("false)'''

#if-elif-else condition by using membership operators:
