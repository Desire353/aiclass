class Car:
    def __init__(self,color,brand,siting_capacity):
        self.color=color
        self.brand=brand
        self.sitting_capacity=siting_capacity

    color=str(input("Enter the favorite color of the car: "))
    brand=str(input("Enter the favorite brand of the car: "))
    sitting_capacity=int(input("Specify the sitting capacity of the car: "))


    

    print(f'The car is of {color} color, it is of {brand} brand and it has the sitting capacity of {sitting_capacity}')
    