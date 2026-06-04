#Polymorphism with functions and methods
#Base Class
class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return "The area of the shape is not defined."

#Derived Class 1
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle") #Call the constructor of the base class to initialize the name attribute
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

#Derived Class 2
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

shapes = [Rectangle(4, 5), Circle(3)]
for shape in shapes:
    print(f"{shape.name} area: {shape.area()}") 


# polymorphism with abstract base class
from abc import ABC, abstractmethod 

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass
class Car(Vehicle):
    def start_engine(self):
        return "The car engine has started."
class Motorcycle(Vehicle):
    def start_engine(self):
        return "The motorcycle engine has started."

#Function that demonstrates polymorphism
def start_vehicle_engine(vehicle):
    print(vehicle.start_engine())
    
car = Car()
motorcycle = Motorcycle()
start_vehicle_engine(car)
start_vehicle_engine(motorcycle)