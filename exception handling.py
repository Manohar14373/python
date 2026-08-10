#exception handling
'''while True:
    try:
        a=int(input("a value"))
        b=int(input("b value"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends......")'''



#regex(regular expressions)
'''a="codegnan is in vija"
print(a)'''


'''a="codegnan\nis\tin\nvija"
print(a)'''


#rstring
'''a=r"codegnan\nis\tin\nvija"
print(a)'''

#compile(),search(),findall(),split(),sub()

#sequence characters
'''\w->it matches alphanumeric
\W->it matches non-alpha numeric
\d->it matches any digit
\D->it matches non-digit
\s->it represent white spaces
\S->it represent non-white spaces'''


#compile()
import re
a="mat cat cap maths money cash code cup dog donkey mug"
'''b=re.compile(r"m\w\w\w\w")
print(b)

#search()
c=b.search(a)
print(c)'''


#findall()
'''c=re.findall(r"c\w+",a)
print(c)

d=re.findall(r"m\w+",a)
print(d)

e=re.findall(r"d\w+",a)
print(e)'''

#split()
'''d=re.split(r"m",a)
print(d)

e=re.split(r"\s",a)
print(e)'''

#sub()
'''f=re.sub("m","a",a)
print(f)'''


'''b="year 2026 month 7 date 29"
c=re.findall(r"\d+",b)
print(c)'''


e="code dog donkey"
'''f=re.findall(r"d\w+",e)
print(f)'''

'''g=re.findall(r"\bdo\w+",e)
print(g)'''
