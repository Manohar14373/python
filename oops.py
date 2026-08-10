#oops
#syntax
'''class classname():
    #attributes
    name="bindu"
    age=20
    place="machili"
    def fname(method_name):
        print("statements.......")
a=classmate()
a.fname()'''


#class declaration
'''class details():
    name="bindu"
    age=20
    place="machili"
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display()'''


#object instantiation
'''class Details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
            print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.data("bindu",21,"vija")
a.display()
b=Details()
b.data("manasa",22,"guduru")
b.display()'''


#object initialization
'''class details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details("manohar",22,"guduru")
print(dir(a))
a.display()'''




#object initialization
'''while True:
        class details():
                #creating a constructor
                def __init__(self,tour,city,place):
                    self.tour=tour
                    self.city=city
                    self.place=place
                def display(self):
                    print(self.tour,self.city,self.place)
            tour=input("enter the tour :")
            city=input("enter the city:")
            place=input("enter the place:")
            a=details(tour,city,place)
            a.display()'''



'''class details():
    #creating a constructor
    def __init__(self):
        self.name=input("enter the name:")
        self.age=int(input("enter the name:"))
        self.place=input("enter the place:")
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display()'''



#diff b/w _and__
'''class employee1():
    def __init__(self):
        self.name="bindu"
        self._mailid="bindu@naidu.com"
        self.__salary=10000
a=employee1()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee1__salary)'''


'''class employee1():
    def __init__(self):
        self.name="bindu"
        self._mailid="bindu@naidu.com"
        self.__salary=10000 #private variable
class employee2():
    def __init__(self):
        self.name="maohar"
        self._mailid="manohar@codegnan.com"
        self.__profit=20000 #private variable
a=employee1()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee1__salary)
a=employee2()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee2__profit)'''


#operator overloading(same method ,different parameters)
'''a=2;b=4
print(a+b)
print(a.__add__(b))
print(a.__add__(5))
print(a.__sub__(1))
print(a.__mul__(10))
#print(a.__div__(2))
print(a.__pow__(2))
print(a.__ge__(7))
print(a.__le__(10))
print(a.__eq__(2))
a=[2,3,4,5,6,7,8];b=[4,5,6,7,8,9,10]
print(a+b)
print(a.__add__(b))
print(a.__getitem__(2))
print(b.__getitem__(5))
a="code";b="gnan"
print(a+b)
print(a.__add__(b))
a="python";b="course"
print(a.__add__(" "+b).title())
print("manohar".__add__("g"))'''


#operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(5)
y=B(4)
print(x+y)'''


#method overloading
'''class new():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is ",a+b+c)
        elif a!=None and b!=None:
            print("the product is",a*b)
        else:
            print("program ends")
a=new()
a.sum()
a.sum(4,5,6)
a.sum(6,3)'''


#method overriding
'''class Animal():
    def speak(self):
        print("animals can make sounds")
class Dog():
    def speak(self):
        print("Dog barks")
a=Animal()
b=Dog()
a.speak()
b.speak()'''


'''class car():
    def vehical(self):
        print("Thar")
class bike():
    def vehical(self):
        print("Vespa")
a=car()
b=bike()
a.vehical()
b.vehical()'''


#single inheritance
'''class RBI():
    cash=100000
    def available_cash(cls):
        print("availale_cash is",cls.cash)
        print("available_cash is",RBI.cash)
class SBI(RBI):
    pass
class HDFC(RBI):
    cash=50000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''


#multiple inheritance
'''class Father():
    def Height(cls):
        print("height is 5.5 inches")
class Mother():
    def Weight(cls):
        print("Weight is 60kgs")
class Kid():
    def dob(cls):
        print("just born....")
a=Father()
b=Mother()
c=Kid()
a.Height()
b.Weight()
c.dob()'''


'''class Father():
    def Height(cls):
        print("height is 5.5 inches")
class Mother():
    def Weight(cls):
        print("Weight is 60kgs")
class Kid(Father,Mother):
    def dob(cls):
        print("just born....")
c=Kid()
c.Height()
c.Weight()
c.dob()'''




#multi_level inheritance
'''class Grand_Parent():
    def G(cls):
        print("Grand_Parent is 10 acres")
class Parent():
    def p(cls):
        print("Parent is in house")
class child():
    def c(cls):
        print("child in car")
a=Grand_Parent()
b=Parent()
c=child()
a.G()
b.p()
c.c()'''


'''class grandparent():
    def land(self):
        print("10 acres")
class parent(grandparent):
    def house(self):
        print("100 sqft")
class child(parent):
    def car(self):
        print("BMW")
a=child()
a.land()
a.house()
a.car()'''


#hierarchical inheritance()
'''class employee():
    def company(self):
        print("google")
class trainer(employee):
    def teaching(self):
        print("trainer teach the code")
class developer(employee):
    def code(self):
        print("developer develops the code")
a=trainer()
a.teaching()
a.company()
b=developer()
b.code()
b.company()'''


'''class Animal():
    def sound(self):
        print("Animal make sounds")
class Dog(Animal):
    def sound(self):
        print("Dog says: Bark")
class cat(Animal):
    def sound(self):
        print("cat says: Meow")
class cow(Animal):
    def sound(self):
        print("cow says: Moo")
a=Dog()
b=cat()
c=cow()
a.sound()
b.sound()
c.sound()'''


'''class Vehical():
    def wheels(self):
        print("four willer Vehical")
class Car(Vehical):
    def wheels(self):
        print("car is a four willer")
class Bike(Vehical):
    def wheels(self):
        print("Bike is a two willer")
class Bus(Vehical):
    def wheels(self):
        print("Bus is a four willer")
a=Car()
b=Bike()
c=Bus()
a.wheels()
b.wheels()
c.wheels()'''


#hybrid inheritance
'''class Person():
    def Details(self):
        print("manohar")
class Trainer(Person):
    def Teaching(self):
        print("Trainer teach the subject")
class Student(Person):
    def study(self):
        print("preparing for exams")
class program_manager(Trainer,Student):
    def manager(self):
        print("assign the classes")
a=program_manager()
a.Details()
a.Teaching()
a.study()'''


#super()
'''class parent():#super classh
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):#sub class
    def __init__(self,name,age):
        self.age=age
        super().__init__(name)
        print("child constructor")
a=child("manohar",22)
print(dir(a))
print(a.name)
print(a.age)'''



#encapsulation
#public data
'''class parent():
    publicdata=100
    def method1(self):
        print(self.publicdata)
class child(parent):
    def method2(self):
        print(self.publicdata)
obj1=child()
obj1.method1()
obj1.method2()'''


#_protectedata()
'''class parent():
    _protecteddata=10
    def method1(self):
        print(self._protecteddata)
class child(parent):
    def method2(self):
        print(self._protecteddata)
obj1=child()
obj1.method1()
obj1.method2()
print(obj1._protecteddata)'''


#private data
'''class parent():
    __privatedata="manohar"
    def method1(self):
        print(self.__privatedata)
class child(parent):
    def method2(self):
        print(self._parent__privatedata)
obj1=child()
obj1.method1()
obj1.method2()'''


#abstraction
'''class A():
    def method1(self):
        pass
obj1=A()
obj1.method1()'''

'''class A():
    def method1(self):
        print("python")
obj1=A()
obj1.method1()'''


'''from abc import ABC,abstractmethod
class A():
    def method1(self):
        print("data")
obj1=A()
obj1.method1()'''


'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        print("codegnan")
obj1=A()
obj1.method1()'''
      



'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("python course")
    @abstractmethod
    def method3(self):
        print("meachine learning")
class B(A):
    def method1(self):
        print("data science")
obj1=B()
obj1.method1()
obj2.method2()
obj3.method3()'''













