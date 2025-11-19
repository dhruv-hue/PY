# i=0

# def main():

#     print("Enter In Function")
#     if i<5:
#         i += 1
#         print(i)
#     main()
#     print("exit from function")

# main()

#######

def main(i=0):
    print("Enter In Function")
    if i < 5:
        i += 1
        print(i)
        main(i)
    else:
        print("Exit from function")

# main()

####3########

def factorial(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*factorial(n-1)

print(factorial(5))