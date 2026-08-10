#generators
#[expr for var in collection/rabge]
'''a=[i for i in range(16)]
print(a)
print(type(a))'''


#(expr for var in collection/range)
a=[i for i in range(16)]
'''print(*a)
print(type(a))

b=list(a)
print(b)


#print(tuple(a))
print(set(a))'''



#generators
'''a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter the values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        #return a
    return a
print(check(a,b))'''


#yield v/s return
'''def mygen():
    #return "vja"
    #return "hyd"
    #return "vzg"
    return "vja","hyd","vzg"
print(*mygen())'''


'''def mygen():
    yield "python"
    yield "java"
    yield "DSA"
print(*mygen())'''


'''#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))
#print(next(d))stop iteration'''


#built_in functions

#print(dir())

#print(dir("__builtins___"))

#formkeys()
'''a="codegnan"
print(a)
print(list(a))
print(tuple(a))
print(set(a))

#print(dict(a))
b=dict.fromkeys(a)
print(b)

c=dict.fromkeys(a,"bindu")
print(c)

c["d"]="python"
print(c)'''


#eval()
'''while True:
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)'''

'''while True:
    a=float(input("a value"))
    b=float(input("b value"))
    print(a+b)'''

'''while True:
    a=input("a value")
    b=input("b value")
    print(a+b)'''


'''while True:
    a=eval(input("a value"))
    b=eval(input("b value"))
    print(a+b)'''


#zip()->we can combine multiple collections
#into one collection
'''a=[10,20,30,40,50]
names=["manohar","bindu","uma","nani","brother"]
print(a+names)


b=zip(a,names)
print(b)

c=list(zip(a,names))
print(c)

c=tuple(zip(a,names))
print(c)

c=set(zip(a,names))
print(c)

c=dict(zip(a,names))
print(c)'''


#enumerate()->we can give counter to the collection
#names=["manohar","bindu","uma","nani","brother"]
'''for i in range(len(names)):
    print(i,names[i])

b=list(enumerate(names))
print(b)

b=list(enumerate(names,10))
print(b)

b=dict(enumerate(names,100))
print(b)'''


#ASCII


#chr()
#ord()
'''print(chr(65))

print(chr(90))

print(chr(92))

print(ord("z"))

print(ord("y"))'''

'''for i in range(65,91):
    print(chr(i),end=" ")

for i in range(97,123):
    print(chr(i),end=" ")'''


'''name=input("enter the name:")
for i in name:
    print(i,"-",ord(i))'''



#BMI
'''while True:
    weight=float(input("enter the weight:"))
    height=float(input("enter the height:"))
    BMI=(weight/height**2)
    if BMI<=18.5:
        print("under weight")
    elif BMI>18.5 and BMI<=24.5:
        print("Healthy weight")
    elif BMI>24.5 and BMI<=29.5:
        print("Over weight")
    elif BMI>30.5:
        print("Obesity")'''



#annonymous function(nameless functions)

#write a function to calculate 2*x+5 where x=5

'''def cal(x):
    print(2*x+5)
cal(5)'''


'''def f():
    x=int(input("value"))
    print(2*x+5)
f()'''


#syntax
#a=lambda arg:expr
'''a=lambda x:2*x+5
print(a(5))'''


'''a=int(input())
b=lambda x:2*x+5
print(b(a))'''



'''a=lambda x,y:x*y
print(a(3,5))'''


'''x=int(input())
y=int(input())
z=lambda x,y:x*y
print(z(x,y))'''
      

'''a="codegnan"
#CODEGNAN
b=lambda x:x.upper()
print(b(a))'''

'''a=lambda a:a.upper()
print(a("codegnan"))'''


'''a="python course"
#python course
b=lambda a:a.title()
print(b(a))'''

#firstname+lastname=fullname
'''fname=input("fist name")
lname=input("last name")
fullname=lambda fname,lname:(fname+" "+lname).title()
print(fullname(fname,lname))'''

'''fname,lname=[x for x in input("enter the names").split(",")]
fullname=lambda fname,lname:(fname+" "+lname).title()
print(fullname(fname,lname))'''


#filter()
a=[10,30,50,100,127,39,45,67,200]
'''if a%2==0:
 print(a)'''

'''for i in a:
  if i%2==0:
      print(i)'''

'''b=list(filter(lambda x:x%2==0,a))
print(b)'''



'''a=[[],(),set(),{},"",None,5,8.9,"python",5+9j,True,False]
b=list(filter(None,a))
print(b)'''

        

    
