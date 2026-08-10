#global and local variables
#first case of global variable
'''a=4
def check1():
    print("inside value is",a)
check1()
print("outside value is",a)'''


#second case of global variable
'''a=2
def check2():
    a=5
    a=a**2
    print("inside value is",a)
check1()
print("outside value is",a)'''


#third case of both global and local variables
'''a=6
def check3():
    a=10
    print("inside value is",a)
    a=10
    print("updated value is",a+5)
    b=13#local variable
    b=b+a
    print("value of b is",b)
check3()
print("a value is",a)
print("b value is",b)'''


#usage of global keyword
'''a=4
def final():
    global a,b
    print("inside value is",a)
    a=15
    print("update value is",a)
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''


'''students=int(input("no of students"))
present=0
absent=0
for i in range(1,students+1):
    attendence=input(f"student {i} present/absent")
    if attendence=="present":
        p+=1
    elif attendence=="absent":
        a+=1
print("........attendence report ..........")
print("total students",students)
print("total presenties",present)
print("total absenties",absent)'''




    
        
        
    

    
    
    



