students=["ram", "shyam","mahakal","subh ","labh"]

students.append("nisha")
print(students)

students.remove("nisha")
print(students)

# students.count()
# print(students)

total=len(students)
print(total)

for i in students:
    print(i)

first=students[0]
last=students[-1]

print(first)
print(last)

students.sort()
print("alphabetical order:",students)

students_copy=students.copy()
print(students_copy)

####extend method for merge 

new_stu=["hi","hello"]
students.extend(new_stu)
print(students)

students.clear()
print(students)

if not students:
    print("it is empty ")