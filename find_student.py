def find_student(student):
      student=student.lower()
      students=["Sana","Sumaira","Muskan","Maria","Khadija","Fatima"]
      for name in students:
            name=name.lower()
            if name==student:
                  return name
      else:
            print(f"{student} is not found in list.")
l=[]
num=int(input("How many students you want to find out in list? "))
for i in range(num):
      student=input("Which student you want to find out? ")
      result=find_student(student)
      if result is not None:
            l.append(result)
print(l)
