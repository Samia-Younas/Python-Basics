phone_book={"ali":"0302789746","muskan":"030387948","sana":"030839451"}
print("1.Add\n2.search\n3.Delete")
choice=int(input("Enter your choice: "))
match(choice):
    case 1:
        name=input("Enter which name you want to add? ").lower()
        number=input("Which number you want to insert? ")
        phone_book[name]=number
        print(phone_book)
    case 2:
        name=input("Enter which name you want to search? ").lower()
        for key , value in phone_book.items():
            if name==key:
                print(key,value)
        else:
            print(f"{name} not found")
    case 3:
        name=input("Enter which name you want to delete? ")
        phone_book.pop(name)
        print("Dictionary after deleting values...")
        print(phone_book) 
    case _:
        print("Invalid Input")
