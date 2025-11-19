class Calc:
    
    def __init__(self,a,b):
        self.a=a
        self.b=b
        
    ####addition
    ####substraction
    ####multiplication
    ####division

    def display(self):
        print("output:")
    


while True:

    print("1.addition:")
    print("2.substraction:")
    print("3.multiplication:")
    print("4.division")
    print("5.exit:")

    choice=int(input("enter the operation you want to perform :"))

    n1=float(input("enter the 1st number :"))
    n2=float(input("enter the 2nd number :"))

    a=Calc(n1)
    b=Calc(n2)

   
