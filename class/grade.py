class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return 'A'
        elif self.marks >= 80:
            return 'B'
        elif self.marks >= 70:
            return 'C'
        elif self.marks >= 60:
            return 'D'
        else:
            return 'F'

    def display_details(self):
        grade = self.calculate_grade()
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Grade: {grade}")

# Create student objects
student1 = Student('John Doe', 85)
student2 = Student('Jane Doe', 92)

# Display student details
print("Student 1 Details:")
student1.display_details()
print("\nStudent 2 Details:")
student2.display_details()


