# class Time:
#     def __init__(self,employee="not know",salary=1000):
#         self.employee=employee
#         self.salary=salary

#     def display(self):
#         print(f"the name of employee is {self.employee} \n the salary of the employee is {self.salary}")

# time1=Time("raj",2000)
# time1.display()
# time2=Time("ravi",3000)
# time2.display()

class Addition:
    def __init__(self,t1,t2):
        self.t1=t1
        self.t2=t2
        
    def __add__(self,a1):

        temp=Addition(10,20)
        temp.t1=self.t1+a1.t1
        temp.t2=self.t2+a1.t2
        temp=self.t2+a1.t2
        return temp

        
        # self.a1=a1
        # self.a2=a2

    def display():
        print(f"the addition of two number is {t3}")

t1=Addition(20,20)
t2=Addition(40,20)
t3=t1+t2

t3.display()
