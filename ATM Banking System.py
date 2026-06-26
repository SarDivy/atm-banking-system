def title():
    print("(============= ATM Banking System =============)")
title()
num=int(input("How many customers:"))

customers=[]
for i in range(num):
    customer={}
    name=input("Name:")
    pin=int(input("PIN:"))
    balance=int(input("Balance:"))

    customer["name"]=name
    customer["PIN"]=pin
    customer["balance"]=balance
    
    print("Note: For depositing money enter 1 and For withdraw of money enter 2")
    want=int(input("Enter what you want:"))
    if want==1:
        deposit=int(input("How many money you want to deposit:"))
        def deposit_money(balance,deposit):
            return balance+deposit
        a=deposit_money(balance,deposit)
        def check_balance(a):
            return a
        b=check_balance(a)
        print("Now Bank Balance:",b)
        if b>=10000:
            def account_type(b):
                return "Premium"
            c=account_type(b)
            print("Account Status:",c)
            customer["type"]=c
        else:
            def account_type(b):
                return "Normal"
            d=account_type(b)
            print("Account Status:",d)
            customer["type"]=d
        print("Account Updated")
        customer["updated balance"]=b
    elif want==2:
        withdraw=int(input("How many money you want to withdraw:"))
        if balance>=withdraw:
            def withdraw_money(balance,withdraw):
                return balance-withdraw
            x=withdraw_money(balance,withdraw)
            def check_balance(x):
                return x
            y=check_balance(x)
            print("Remaining Bank balance:",y)
            if y>=10000:
                def account_type(y):
                    return "Premium"
                z=account_type(y)
                print("Account Status:",z)
                customer["type"]=z
            else:
                def account_type(y):
                    return "Normal"
                u=account_type(y)
                print("Account Status:",u)
                customer["type"]=u
            print("Account Updated")
            customer["updated balance"]=y
        else:
            print("Insufficient Balance")
            customer["updated balance"]=balance
            if balance>=10000:
                def account_type(balance):
                    return "Premium"
                k=account_type(balance)
                print("Account Type:",k)
                customer["type"]=k
            else:
                def account_type(balance):
                    return "Normal"
                l=account_type(balance)
                print("Account Type:",l)
                customer["type"]=l
        if want!=1 and want!=2:
            customer["updated balance"]=balance
            if balance>=10000:
                def account_type(balance):
                    return "Premium"
                m=account_type(balance)
                print("Account Type:",m)
                customer["type"]=m
            else:
                def account_type(balance):
                    return "Normal"
                n=account_type(balance)
                print("Account Type:",n)
                customer["type"]=n
                
        
    customers.append(customer)
search=input("Search Name:")

for customer in customers:
    if search==customer["name"]:
        print("Balance:",customer["updated balance"])
        print("Account Type:",customer["type"])

prem=0
norm=0
for customer in customers:
    if customer["updated balance"]>10000:
        prem+=1
    else:
        norm+=1
print("Premium Accounts:",prem)
print("Normal Accounts:",norm)

highest=customers[0]["updated balance"]
for customer in customers:
    if customer["updated balance"]>highest:
        highest=customer["updated balance"]
print("Highest Balance:",highest)
for customer in customers:
    if highest==customer["updated balance"]:
        print("Richest Customer",customer["name"])
        


    
