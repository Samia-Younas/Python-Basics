#Union and intersection
a={1,3,5,7,8}
b={9,5}
print("Union",a.union(b))
print("Intersection",a.intersection(b))
print("Difference a-b",a.difference(b))
print("Difference b-a",b.difference(a))
#Alternate method for union
union=set()
for i in a:
    union.add(i)
for i in b:
    union.add(i)
print(f"Union set of set {a} and {b} is {union}")
#Alternate method for Intersection
Intersection=set()
for i in a:
    for j in b:
        if i==j:
            Intersection.add(j)
print(f"Intersection of set {a} and {b} is {Intersection}")
