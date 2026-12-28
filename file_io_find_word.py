f=open("File.txt","r")
data=f.read()
f.close
word=input("Enter the word which you want to find out?")
if word in data:
  print(f"{word} found!")
else:
  print(f"{word} not found!")
