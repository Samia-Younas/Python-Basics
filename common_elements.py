#Method 1
Python_set={"Sana","Fatima","Khadija","Momina"}
AI_set={"Mamuna","Alia","Khadija"}
for i in Python_set:
    i=i.lower()
    for j in AI_set:
        j=j.lower()
        if i==j:
            print(j)
#Alternate Method
Python_set={"Sana","Fatima","Khadija","Momina"}
AI_set={"Mamuna","Alia","Khadija"}
print(Python_set & AI_set)
