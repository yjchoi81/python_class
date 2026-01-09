class Car:
    count = 0
    def __init__(self, color:str, speed:int, price:int, weight:str):
        self.color = color
        self.speed = speed
        self.weight = weight
        self.__price = price
        Car.count +=1
        
    def accel(self):
        self.speed += 10
        
    def brake(self):
        self.speed -= 5
        if self.speed < 0:
            self.speed = 0
            
    def set_price(self, price):
        self.__price = price
        
    def print_info(self):
        print(f"A {self.color} car is driving at Speed: {self.speed} (price: {self.__price}, weight: {self.weight})")
        
    def set_color(self, color):
        self.color = color      
        
    @classmethod
    def create_red_car(cls, speed, price, weight):
        return cls("red", speed, price, weight)
    
    @staticmethod
    def kmh_to_mph(speed):
        return speed*0.6213
    
# bluecar = Car("Blue", 100, 100, "1.5t") 
# bluecar.print_info() 
# redcar = Car("red", 1000, 1000, "1.5t")
# redcar.print_info() 
# print(f"Count : {redcar.count}") 
# print(f"Count : {redcar.count}")
# car = [Car("red", 1000, 1000, "1.5t") for _ in range(100)] 
# assert car[0].count == car[-1].count 
# print(Car.count) 
# red_car = Car.create_red_car(100,1000,"1.5t")
# red_car.print_info() 
# print(f"100km/h to mile :{Car.kmh_to_mph(100)}")

# PassengerCar 클래스
class PassengerCar(Car):
    num_seats = 5
    
    def enable_parking_assist(self):
        pass
    
    def accel(self):
        self.speed += 5
    
    def brake(self):
        self.speed -= 2
        if self.speed < 0:
            self.speed = 0

# SUV 객체 생성
suv = Car("Blue", 100, 1000, "1.5t")
suv.print_info()

