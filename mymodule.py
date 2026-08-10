'''def greetings(name):
    print("welcome",name)'''

'''a=4
b=5
print(a+b)'''

'''a=int(input("a value"))
b=int(input("b value"))
print(a+b)'''

'''details={"idnos":[10,20,30],"names":["ail","teja","sai"],"marks":[60,70,80]}'''

'''if __name__=="__main__":
    a=[10,20,30,40,50]
    a.append("code")
    a.extend("code")
    print(a)'''



'''def dummy():
    if __name__=="__main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()'''


#math module
'''import math
print(math.pi)
print(math.pi*4)
print(math.sqrt(2))
print(math.log(2))
print(math.tan(45))
print(math.cos(60))
print(math.sin(30))
print(math.pow(2,4))
print(math.ceil(6.9))
print(math.floor(6.11))'''


'''from math import pi,sqrt,log,tan
print(pi)
print(sqrt(4))
print(log(6))
print(tan(45))'''


#sys module
'''import sys
print(sys.version)
print(sys.path)'''


#os module
'''import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.chdir("C:\\Users\\Manohar\\Downloads"))
print(os.listdir())'''

#random module
'''import random
a=random.sample(range(10,40),5)
print(a)'''


#randint()
'''import random
a=random.randint(50,60)
print(a)'''


#choice()
'''import random
a=[30,40,50,60,70]
b=random.choice(a)
print(b)'''

#Dice game
'''import random
while True:
    input("enter the roll of Dice:")
    a=random.randint(1,6)
    print(a)
    option=int(input(choose the options:
                                         1.yes
                                         2.no))
    if option==1:
        continue
    elif option==2:
        break
    else:
        print("invalid option")'''



