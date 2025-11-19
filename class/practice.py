class Project:

    def __init__(self,name ,marks):

        self.name=name 
        self.marks=marks

    def grade(self):
        if self.marks < 0 or self.marks > 100:
            raise ValueError("Marks are out of range (0-100)")
        elif self.marks>90 :
            return 'A'
        elif self.marks>75:
            return 'B'
        elif self.marks>60:
            return 'C'
        elif self.marks>45:
            return 'D'
        elif self.marks>35:
            return 'E'
        else:
            return 'F'
    
    def display(self):

        grade1=self.grade()
        print(f"name:{self.name}")
        print(f"marks:{self.marks}")
        print(f"grade:{self.grade()}")

    ######creating student object########

def main():
    students=[]
    while True:

        name1=input("enter the name of students or type 'quit' for exit:")
        if name1=='quit':
            break
        marks1=float(input("enter the marks of students:"))

        students.append(Project(name1,marks1))
        # stu1=Project(name1,marks1)

# stu1=Project('john 1',80)
# stu2=Project('john 2',60)

    ######display student details########
    for i, student in enumerate(students, start=1):
        print(f"\nStudent {i} details:")
        student.display()

# print("2nd student details: ")
# stu2.display()

main()