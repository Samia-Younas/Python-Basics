def sum_of_armstrong_number(n):
    sum=0
    i=1
    while(i<=n):
        sum=sum+(i*i*i)
        i=i+1
    else:
        print(f"Sum of armstrong numbers till {n} is {sum}")
sum_of_armstrong_number(7)
