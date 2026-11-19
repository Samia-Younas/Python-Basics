s=int(input("Enter time in seconds: "))
seconds=s
hours=s//3600
s=s%3600
minutes=s//60
s=s%60
print(f"{seconds} are equal to {hours} hours , {minutes} minutes and {s} seconds")
