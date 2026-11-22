sen={}
sentence=input("Enter  a sentence:")
a=sentence.split()
for i in a: 
    sen[i]=len(i)
print(sen)
