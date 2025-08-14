def kilometer_conveter():
    
    kilometers=float(input("Enter kilometers: "))
    miles=kilometers*0.621371

    print(f'{kilometers} km = {miles:.2f} miles')


def temp_conveter():
    temp_c=float(input("Enter temp_c: "))
    temp_f=(temp_c*9/5)+32

    print(f'{temp_c} C = {temp_f:.2f} F')


def calculate_discount():
    cost=float(input("Enter the cost: "))
    if cost > 100:
        final=cost*0.8
    elif cost >= 50:
        final= cost*0.9
    else:
        final= cost
    
    print(f'Discounted cost is :Mk{final:.2f}')


def main():
    print("Welcome to Smart Tools!")
    print('1.Kilometers to Miles converter')
    print('2.Temperature converter (C to F)')
    print('3.shop Discount Calculater')


    choice=input('choose an option (1-3):')
    if choice=="1":
        kilometer_conveter()
    elif choice=="2":
     temp_conveter()
    elif choice=="3":
     calculate_discount()
    else:
     print("invalid choice. Try again.")

main()


    

 






























































