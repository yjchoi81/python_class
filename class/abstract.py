from abc import ABC, abstractclassmethod

class Vehicle(ABC):
    @abstractclassmethod
    def start_engine(self):
        pass
    @abstractclassmethod
    def stop_engine(self):
        pass
class Car(Vehicle):
    def __init__(self, color, weight, price):
        self.color = color
        self.weight = weight
        self.price = price
        
    def start_engine(self):
        print("시동")
        
    def stop_engine(self):
        print("멈춤")    
            
v= Car("레드", "10.5톤", 100)
    