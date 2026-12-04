try:
    age=int(input("Enter age:"))
    if age<0:
      print("Age cannot be negative.")
    elif age>=18:
        print("Adult")
    else:
        print("Minor")
except ValueError:
    print("Wrong input")
