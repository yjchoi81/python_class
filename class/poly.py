class Car:
    color =""
    weight = ""
    price = 0
    
    def __init__(self,color, weight, price): #constructor
        self.color = color
        self.weight = weight
        self.price = price
        
    def accel(self):
        print("부릉부릉")
    
    def brake(self):
        print("끼익")
        
class Sedan(Car):
    def __init__(self, color, weight, price):
        super().__init__(color, weight, price)
    #Override
    def accel(self):
        super().accel()
        print("[세단]이 부드럽게 출발")
    
    #Override
    def brake(self):
        super().brake()
        print("[세단]이 부드럽게 감속")

class PickupTruck(Car):
    def __init__(self, color, weight, price):
        super().__init__(color, weight, price)
    #Override
    def accel(self):
        super().accel()
        print("[트럭]이 강하게 출발")
        
    def brake(self):
        super().brake()
        print("[트럭]이 강하게 감속")
        
car_list = [Car("Red", "1.0T", 100),
            Sedan("Blue", "1.3T", 1000),
            PickupTruck("Black", "1.5T", 10000)
            
            ]
for c in car_list:
    c.accel()
    c.brake()