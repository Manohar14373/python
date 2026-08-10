#ATM Application
while True:
    Account=100000
    password=1234
    card=input("Insert the card")
    if card=="c": 
        print("Welcome manohar")
        password=int(input("enter the password"))
        if password==password:
            option=int(input('''choose the option
                                1.balance enq
                                2.withdraw'''))
            if option==1:
                print("acc bal is",Account)
            elif option==2:
                money=int(input("enter the amount"))
                print(money)
                balance=Account-money
                print("rem acc bal is",balance)
            else:
                print("invalid option")
        else:
            print("incorrect password")
    else:
        print("invalid card")
                     





    
    
