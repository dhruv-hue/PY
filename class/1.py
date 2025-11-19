class democlass:
    pass

#create a object of class
obj=democlass()
help(democlass)
dir(democlass)

class display:

    def setvalue(self,a,b):
        print("welcome to class")
        print(f"the sum of a and b is {self.a+self.b}")


d1= display()
d1.setvalue(10,20)
d1.displaymessage()