class Addition:
    def __init__(self, t1, t2):
        self.t1 = t1
        self.t2 = t2

    def __add__(self, a1):
        t1 = self.t1 + a1.t1
        t2 = self.t2 + a1.t2
        temp = Addition(t1, t2)
        return temp

    def display(self):
        print(f"The addition of two numbers is ({self.t1}, {self.t2})")

t1 = Addition(20, 20)
t2 = Addition(40, 20)
t3 = t1 + t2
t3.display()
