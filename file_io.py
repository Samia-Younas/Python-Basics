#write
file=open("File.txt","w")
file.write("File for write")
file.close()
#Read
file=open("File.txt","r")
print(file.read())
file.close()
