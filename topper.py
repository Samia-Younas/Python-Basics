student={}
for i in range(1,6):
    name=input("Enter name: ")
    marks=int(input("Enter marks:"))
    student[name]=marks
print(student)
marks=-1
topper=""
for key,value in student.items():
    if value>marks:
        marks=value
        topper=key
print(f"Higest marks are  {marks} of {topper}")
