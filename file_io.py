#write
file=open("File.txt","w")
file.write("File for write")
file.close()
print("Data added!")
#Read
file=open("File.txt","r")
data=file.read()
print(data)
file.close()
