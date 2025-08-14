def judge(point):
    if int(point) > 36:
        return "failed"
    else:
        return "passed"
    
point=input("Enter your points: ")
comment=judge(point)
print(f'You have { comment } with { point } points!')
