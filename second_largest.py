# Find largest and second largest number without using max() or sort()
number=[]
for num in range(6):
     value=int(input(f"Which number you want to enter on {num} memory location in list?"))
     number.append(value)
print(number)
second_largest=largest=float('-inf')
for num in number:
     if num>largest:
          second_largest=largest
          largest=num
     elif num>second_largest and num!=largest:
          second_largest=num
print(f"Largest number in list is {largest}")
print(f"Second Largest number in list is {second_largest}")
