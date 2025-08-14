def calculator(num1,num2,operator):
    if operator =="+":
        return num1+num2
    elif operator =="-":
        return num1-num2
    elif operator =="/":
        return num1/num2
    elif operator =="*":
        return num1*num2
    else:
        return "invalid operation!"
    
num1=float(input("Enter the first number: "))
operator=(input("Enter the intended operator: "))
num2=float(input("Enter the second number: "))
    

expected_result=calculator(num1,num2,operator)

print(f'{num1} {operator} {num2} is {expected_result}')
    

