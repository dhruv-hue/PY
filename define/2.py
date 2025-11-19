
def getstudent():
    a = int(input("enter the 1st student marks:"))
    b = int(input("enter the 2nd student marks:"))
    c = int(input("enter the 3rd student marks:"))
    d = int(input("enter the 4th student marks:"))
    calculate_student(a, b, c, d)

def calculate_student(a, b, c, d):
    total = a + b + c + d
    per = (total * 100) / 400  # Calculate percentage
    grade(per)

def grade(per):
    if per > 80:
        print("A grade")
    elif per > 65:
        print("B grade")
    elif per > 50:
        print("C grade")
    elif per > 35:
        print("D grade")
    else:
        print("Fail")

getstudent()


