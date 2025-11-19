sum1 =0
a=[]

while True:     

        print("1: jeans -100")
        print("2: shirt-200")
        print("3: t-shirt-300")
        print("4: cargo-jeans-400 ")
        print("5: checkout")
        
        z=  input("enter the value of your need")

        if z=='1':
                price=100
                qty= int(input("enter the quantity:"))
                total=price*qty
                # a.append(qty)
                print("your total item is :",qty)
                print("total value is :" ,total)
                sum1=sum1+total
                # print("value of sum is:",sum1)
                a.append({'produstc':"jeans","qty":qty,"total":total})
                # print(a)

        elif z=='2':
                price=200
                qty= int(input("enter the quantity:"))
                total=price*qty
                # a.append(qty)
                print("total value is :" ,total)
                sum1=sum1+total
                # print("value of sum is:",sum1)
                # print(a)
                a.append({'produstc':"shirt","qty":qty,"total":total})


        elif z=='3':
                price=300
                qty= int(input("enter the quantity:"))
                total=price*qty
                a.append(qty)
                print("total value is :" ,total)
                sum1=sum1+total
                print("value of sum is:",sum1)
                print(a)

        elif z=='4':
                price=400
                qty= int(input("enter the quantity:"))
                total=price*qty
                a.append(qty)
                print("total value is :" ,total)
                print("do you want to purchase anything else: yes/no")
                sum1=sum1+total
                print("value of sum is:",sum1)
                print(a)
        elif z=='5':
                for i in a:
                        print(i)
                print(f"you total payable amout is :{sum1}")
                break
        else:
                print("you enter wrong choice ")
                print("your total to payout is :", sum1)
                print(a)
                

# c=sum(a)
# print(c)