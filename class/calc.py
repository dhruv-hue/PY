class Calc:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    # Addition
    def __add__(self, other):
        temp = Calc()
        temp.value = self.a + other.b
        return temp

    # Subtraction
    def __sub__(self, other):
        temp = Calc()
        temp.value = self.a - other.b
        return temp

    # Multiplication
    def __mul__(self, other):
        temp = Calc()
        temp.value = self.a * other.b
        return temp

    # Division
    def __truediv__(self, other):
        temp = Calc()
        temp.value = self.a / other.b
        return temp

    # Display
    def display(self):
        print("Result:", self.value)


# -------------------------- MENU PROGRAM --------------------------
while True:
    print("\n========== CALCULATOR MENU ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("=====================================")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Exiting... Thank you!")
        break

    # Input numbers
    n1 = float(input("Enter first number: "))
    n2 = float(input("Enter second number: "))

    a = Calc(n1)
    b = Calc(n2)

    # Perform operation according to choice
    if choice == 1:
        result = a + b
    elif choice == 2:
        result = a - b
    elif choice == 3:
        result = a * b
    elif choice == 4:
        if b.value == 0:
            print("Error: Cannot divide by zero!")
            continue
        result = a / b
    else:
        print("Invalid choice!")
        continue

    result.display()
