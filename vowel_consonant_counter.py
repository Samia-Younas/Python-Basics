s=input("In which string you want to know vowels and consonants frequency?")
count_vowel=count_consonant=0
a="aeiouAEIOU"
for i in s:
  if i.isalpha():
    if i in a:
      count_vowel=count_vowel+1
    else:
      count_consonant=count_consonant+1
print(f"Frequency of vowel letters={count_vowel}")
print(f"Frequency of consonant letters={count_consonant}")
    
    
