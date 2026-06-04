#Inheritance 
#Using super() to call the parent class's __init__ method
class Car:
    def __init__(self, windows, engine_type):
        self.windows = windows
        self.engine_type = engine_type

    def drive1(self):
        return "The person is driving the car."

class Tesla(Car):
    def __init__(self, windows, engine_type, autopilot):
        super().__init__(windows, engine_type)
        self.autopilot = autopilot
    def drive(self):
        return "The person is driving the Tesla with autopilot."

tesla1 = Tesla(4, "Electric", True)
print(tesla1.windows)
print(tesla1.engine_type)   
print(tesla1.autopilot)
print(tesla1.drive())
print(tesla1.drive1())


#Method Overriding
class Animal:   
    def make_sound(self):
        return "The animal makes a sound."  

class Dog(Animal):
    def make_sound(self):
        return "Woof!"  
class Cat(Animal):
    def make_sound(self):
        return "Meow!"      
dog = Dog()
cat = Cat() 
print(dog.make_sound())
print(cat.make_sound())

#Multiple Inheritance
#When a class inherits from more than one parent class, it is called multiple inheritance. The child class can access attributes and methods from all parent classes.
class A:
    def method_a(self):
        return "Method A from class A"
class B:
    def method_b(self):
        return "Method B from class B"
class C(A, B):
    def method_c(self):
        return "Method C from class C"
c = C()
print(c.method_a())
print(c.method_b())
print(c.method_c())

class Animal:   
    def __init__(self, name):
        self.name = name
    
    def make_sound(self):   
        return "The animal makes a sound."

class Pet:
    def __init__(self, owner):
        self.owner = owner
    
    def play(self):
        return "The pet is playing."

class Dog(Animal, Pet):
    def __init__(self, name, owner):
        Animal.__init__(self, name)
        Pet.__init__(self, owner)
    
    def make_sound(self):
        return "Woof!"

dog = Dog("Buddy", "Alice")
print(dog.name) 
print(dog.owner)
print(dog.make_sound())
print(dog.play())