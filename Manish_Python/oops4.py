#encapsulation with getter and setter method
#Public, protected, and private variables

class Person:
    def __init__(self, name, age):
        self.name = name  # Public variable
        self._age = age   # Protected variable
        self.__ssn = "123-45-6789"  # Private variable
    
    def get_ssn(self):
        return self.__ssn
    
    def set_ssn(self, ssn):
        self.__ssn = ssn

person = Person("Alice", 30)
print(person.name)  # Accessing public variable 
print(person._age)  # Accessing protected variable (not recommended)
# print(person.__ssn)  # This will raise an AttributeError because __ssn is private
print(person.get_ssn())  # Accessing private variable through getter method     

person.set_ssn("987-65-4321")  # Modifying private variable through setter method
print(person.get_ssn())  # Accessing modified private variable through getter method

