print("1.Fahrenheit to celsius.")
print("2.Celsius to fahrenheit.")
choice=int(input("What is your choice? Choice must be between 1 or 2. "))
match choice:
      case 1:
            f=float(input("What is temperature in fahrenheit? "))
            c=(f-32)*5/9
            print(f"{f} fahrenheit Temperature is {c} celsius.")
      case 2:
            c=float(input("What is temperature in celsius? "))
            f=(c*(9/5))+32
            print(f"{c} celsius Temperature is {f} fahrenheit.")
      case _:
            print("Invalid input.")


