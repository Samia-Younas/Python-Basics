L=[]
total=maximum=0
for i in range(0,5):
          marks=int(input("Enter marks: "))
          L.append(marks)
          total=total+L[i]
          if L[i]>maximum:
             maximum=L[i]
average=total/5
print(f"Average marks are {average}")
print(f"Maximum marks in list are {maximum}")
minimum=L[0]
for i in range(1,5):
      if L[i]<minimum:
            minimum=L[i]
print(f"Minimum marks in list are {minimum}")
