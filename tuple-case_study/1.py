stu1=(1,"rahul","python")
print("student details",stu1)
print("student rollnumber",stu1[0])
print("student name",stu1[1])
print("student course",stu1[2])


stu2=(2,"raj","IT")
stu3=(3,"ravi","b.com")
all_stu=(stu1,stu2,stu3)
print("ALL students:",all_stu)

for i in all_stu:
    print(i)

total=len(stu1)
print("total students :",total)

course_to_check="python"
course_found=False
for stu1 in all_stu:
    if course_to_check in all_stu:
        course_found=True
        break
if course_found:
    print("The course'{course_to_check} ' is present ")
else:
    print("The cpourse '{course_to_check} ' is not present")
    

print(type(stu1))