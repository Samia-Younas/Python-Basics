users={"khadija":4792,"fatima":8776,"momina":2564}
response=input("Do you want to login (yes/no)? ").lower()
if response=="yes":
    name=input("Enter your name:").lower()
    password=int(input("Enter your password:"))
    for key,value in users.items():
        if key==name and password==value:
            print("Congratulations!🎉🎉You have been successfully login.✅")
    else:
        print("Wrong password❎")
else:
    print("Exit")
    exit()
