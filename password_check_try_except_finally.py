try:
    password=int(input("Enter password:"))
    print(password)
except:
    print("Password required only in numbers.")
finally:
    print("Try again!")
