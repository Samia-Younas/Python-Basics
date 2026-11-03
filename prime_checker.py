def is_prime(n):
      if n==0 or n==1:
            print(f"{n} is not a prime number.")
      elif n==2:
            print(f"{n} is a prime number.")
      elif n>2:
            for i in range(2,n):
                  if n%i==0:
                        print(f"{n} is not a prime number.")
                        break
             else:
                 print(f"{n} is a prime number.")
      else:
            print(f"{n} is an invalid input.")
a=int(input("About which number you want to know is it prime or not."))
is_prime(a)
              

  
  
