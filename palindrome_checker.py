def check_palindrome(s):
  s=s.lower()
  reversed_s=s[::-1]
  if reversed_s==s:
        print("String is palindrome.")
  else:
         print("String is not palindrome.")
s=input("About which string you want to know is it palindrome or not?")
check_palindrome(s)
      
            

              
