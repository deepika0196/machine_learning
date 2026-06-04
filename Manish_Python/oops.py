# class Calculator:
#     def add(self, a, b):
#         return a + b

#     def subtract(self, a, b):
#         return a - b

#     def multiply(self, a, b):
#         return a * b

#     def divide(self, a, b):
#         if b != 0:
#             return a / b
#         else:
#             raise ValueError("Cannot divide by zero.")

class Dog:
    def __init__(self, name, breed): #init is a special method in Python classes that is called when an instance of the class is created. It initializes the attributes of the class.
        self.name = name
        self.breed = breed
    def bark(self):
        return "Woof!"  

dog1=Dog("Buddy", "Golden Retriever") # dog1 is an instance of the Dog class, created with the name "Buddy" and breed "Golden Retriever". The __init__ method is called to initialize these attributes when the instance is created.
dog2=Dog("Luna", "Labrador Retriever")

print(dog1)
print(dog1.name)
print(dog1.breed)
print(dog1.bark())
print(dog2)
print(dog2.name)
print(dog2.breed)
print(dog2.bark())


