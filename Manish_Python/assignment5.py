##Learning Lambda Functions and Map, Filter, Reduce Functions

#Lambda Function
square = lambda x: x ** 2
print(square(5))

addition = lambda x,y,z:x+y+z
print(addition(10,20,50))

#Map Function
#The map() function applies a given function to all items in an iterable (like a list) and returns a map object (which is an iterator).
numbers = [1,2,3,4,5]
squared_numbers = list(map(lambda x: x ** 2, numbers)) #converting the map object to a list to avoid printing the memory location of the map object
print(squared_numbers)

num1=[1,2,3]
num2=[4,5,6]
added_numbers = list(map(lambda x,y: x+y, num1, num2)) #converting the map object to a list to avoid printing the memory location of the map object
print(added_numbers)

#Converting string to uppercase using map function
names = ["Alice", "Bob", "Charlie"]
uppercase_names = list(map(str.upper, names))
print(uppercase_names)

#you just need to pass the function name and the list/tuple/set to map function

def get_name(person):
    return person['name']

people= [{'name': 'Raj', 'age': 30, 'city': 'New York'},
         {'name': 'Reena', 'age':27, 'city': 'Delhi'}] # dictionary inside a list

names = list(map(get_name, people))
print(names)