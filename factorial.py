def factorial(n):
       fact=1
       for i in range(1,n+1):
              fact=i*fact

       print(f"Factorial of {n} is {fact}.")
n=int(input("Whose number factorial want to find? "))
factorial(n)
