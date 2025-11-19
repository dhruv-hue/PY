from login import *

final=[]
total=0


while True:
    print("1:jeans,price=100")
    print("2:shirt,price=100")
    print("3:t-shirt,price=100")
    print("4:kurta,price=100")
    print("5:checkout")

    a=input("enter the value of your need :")

    if a=='1':
        product="jeans"
        price=100
        qty=int(input("enter tyhe quantity:"))
        sum1=price*qty
        total+=sum1
        print("your product amount is  :",sum1)
        print("tour cart value is :", total)
    elif a=='2':
        product="shirt"
        price=100
        qty=int(input("enter tyhe quantity:"))
        sum1=price*qty
        total+=sum1
        print("your product amount is  :",sum1)
        print("tour cart value is :", total)
    
    elif a=='3':
        product="t-shirt"
        price=100
        qty=int(input("enter tyhe quantity:"))
        sum1=price*qty
        total+=sum1
        print("your product amount is  :",sum1)
        print("total cart value is :", total)

    
    elif a=='4':
        product="kurta"
        price=100
        qty=int(input("enter tyhe quantity:"))
        sum1=price*qty
        total+=sum1
        print("your product amount is  :",sum1)
        print("total cart value is :", total)

    elif a=='5':
        print("your cart:")
        print("your final cart amount is :",total)
        final.append({"product":product,"product_amount":sum1,"final_amount":total})
        print(final)
        

    else:
        print("you enter the wrong choice:")
        continue