#check present students
present_students={"sana","amina","fatima","adeela"}
attendence=input("Whose student attendance you want to check? ")
if attendence.lower() in present_students:
    print("Present")
else:
    print("Absent")
