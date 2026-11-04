n=1
total=0
print("Each subject carries 100 marks.")
while(n<6):
  marks=float(input(f"What are marks of subject{n}?"))
  if marks<=100 and marks>-1:
      total=total+marks
      n=n+1
  else:
       print("Invalid marks! Please enter between 0 to 100.")
percentage=(total/500)*100
print(f"Student scored {percentage}%")
if percentage>=90:
  print("Student got A+ grade")
elif percentage>=80:
  print("Student got A grade")
elif percentage>=70:
    print("Student got B grade")
elif percentage>=60:
    print("Student got C grade")
elif percentage>=50:
    print("Student got D grade")
elif percentage>=40:
  print("Student got E grade.")
else:
  print("Student got F grade.")
  
  
  
  
