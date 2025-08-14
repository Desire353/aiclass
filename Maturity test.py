def check_age(age):
    if int(age)>=18:
        return "You are an adult!"
    
    elif int(age)<18:
        return "You are young!"
    
age=input("Enter your age: ")
x=check_age(age)

print(x)
    

    



