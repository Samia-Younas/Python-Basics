emails=set()
for i in range(5):
    email=input("Enter an email:")
  if "@" not in email or "." not in email:
    print("Invalid email")
    continue
      if email in emails:
          print(f"This email address already exists")
      else:
          emails.add(email)
print(emails)
