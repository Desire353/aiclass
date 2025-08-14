def gudge(point):
    if int(point) > 36:
        return "Fail"
    else: 
        return "Pass" 
point=input("Enter your point: ")
comment=gudge(point)
print(f' You have {comment } with {point } points!')
