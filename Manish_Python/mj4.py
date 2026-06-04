#Operator OVerloading   
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    def __mul__(self, other):
        return Vector(self.x * other.x, self.y * other.y)
    def __eq__(self, other):
        return Vector(self.x == other.x, self.y == other.y) 
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

#Creating objects of the Vector class
v1 = Vector(2, 3)
v2 = Vector(4, 5)   

#Using operator overloading to perform operations on the Vector objects
print(v1 + v2)
print(v1 - v2)
print(v1 * v2)
print(v1 == v2)

#Operator Overloading allows us to define custom behavior for operators when they are used with objects of a class. In this example, we have defined the __add__, __sub__, __mul__, and __eq__ methods to overload the +, -, *, and == operators for the Vector class. This allows us to perform vector addition, subtraction, multiplication, and equality comparison using the standard operators.

#Operator Overloading for Complex Numbers
class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag
    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)
    def __sub__(self, other):
        return Complex(self.real - other.real, self.imag - other.imag)
    def __mul__(self, other):
        return Complex(self.real * other.real - self.imag * other.imag, self.real * other.imag + self.imag * other.real)
    def __truediv__(self, other):
        denom = other.real**2 + other.imag**2
        return Complex((self.real * other.real + self.imag * other.imag) / denom, (self.imag * other.real - self.real * other.imag) / denom)
    def __eq__(self, other):
        return self.real == other.real and self.imag == other.imag
    def __repr__(self): 
        return f"Complex({self.real}, {self.imag}i)"

c1 = Complex(2, 3)
c2 = Complex(4, 5) 

print(c1 + c2)
print(c1 - c2)  
print(c1 * c2)
print(c1 / c2)
print(c1 == c2)
