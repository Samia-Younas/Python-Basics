#remove duplicates from list
List=[2,7,789,89,7,98,9,34,789,7,89]
number_set=set()
for i in List:
    number_set.add(i)
print(number_set)
