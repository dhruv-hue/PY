# from login import *


sum1 = 0
cart = []

while True:
    print("1: Jeans - 100")
    print("2: Shirt - 200")
    print("3: T-Shirt - 300")
    print("4: Cargo-Jeans - 400")
    print("5: Checkout")

    z = input("Enter the value of your need: ")

    if z == '1':
        price = 100
        product = "Jeans"
    elif z == '2':
        price = 200
        product = "Shirt"
    elif z == '3':
        price = 300
        product = "T-Shirt"
    elif z == '4':
        price = 400
        product = "Cargo-Jeans"
    elif z == '5':
        print("\nYour Cart:")
        for i, item in enumerate(cart):
            print("Item " + str(i+1) + ": Product - " + item[0] + ", Quantity - " + str(item[1]) + ", Total - " + str(item[2]))
        print("\nYour total payable amount is: " + str(sum1))
        break
    else:
        print("You entered a wrong choice.")
        continue

    if z in ['1', '2', '3', '4']:
        qty = int(input("Enter the quantity: "))
        total = price * qty
        print("Total value is: " + str(total))
        sum1 += total
        cart.append([product, qty, total])
        print("Added " + product + " to cart.")
