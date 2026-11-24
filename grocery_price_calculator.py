grocery={"flour":250,"Rice":300,"Lentils":270,"Sugar":150,}
print("1.Flour\n2.Rice\n3.Lentils\n4.Sugar\n5.Total bill\n6.Exit")
n=1
flour_price= rice_price=lentils_price= Sugar_price=0
while(n==1):
    choice=int(input("Enter your choice:"))
    match choice:
        case 1:
            flour=float(input("Enter flour wight: "))
            for key,value in grocery.items():
                  if key=="flour":
                    flour_price= flour_price+(value*flour)
        case 2:
            Rice=float(input("Enter rice weight: "))
            for key,value in grocery.items():
                if key=="Rice":
                   rice_price=rice_price+(value*Rice)
        case 3:
            lentils=float(input("Enter lentils weight: "))
            for key,value in grocery.items():
                if key=="Lentils":
                    lentils_price= lentils_price+(value*lentils)           
        case 4:
            Sugar=float(input("Enter rice weight: "))
            for key,value in grocery.items():
                if key=="Sugar":
                    Sugar_price=Sugar_price+(value*Sugar)
        case 5:
            total_bill=flour_price+rice_price+lentils_price+Sugar_price
            print("Total bill is",total_bill)
        case 6:
            print("exit")
            exit()
        case _:
            print("Invalid value")
