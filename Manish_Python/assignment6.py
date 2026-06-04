#Filter Function

def is_even(x):
    return x % 2 == 0 

num1=[10,15,20,25,30]
even_numbers = list(filter(is_even, num1))  
print(even_numbers)

#The filter() function constructs an iterator from elements of an iterable for which a function returns true. In other words, it filters the given iterable with the help of a function that tests each element in the iterable to be true or not.
numbers = [1,2,3,4,5,6,7,8,9,10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers)) #converting the filter object to a list to avoid lazy loading of the filter object
print(even_numbers)

# filter multiple conditions using filter function
numbers = [1,2,3,4,5,6,7,8,9,10]
even_numbers = list(filter(lambda x: x % 2 == 0 and x > 5, numbers))  
print(even_numbers)

#Filter to check where the age is greater than 25
def is_age_greater_than_25(person):
    return person['age'] > 25
people= [{'name': 'Raj', 'age': 21, 'city': 'New Delhi'},
            {'name': 'Reena', 'age':27, 'city': 'mumbai'}]
filtered_people = list(filter(is_age_greater_than_25, people))
print("Name of people whose age is greater than 25",filtered_people)

#Reduce Function
#The reduce() function is a part of the functools module in Python. It applies a specified function cumulatively to the items of an iterable, from left to right, reducing the iterable to a single value.
from functools import reduce

numbers = [1,2,3,4,5]
product = reduce(lambda x, y: x * y, numbers)  
print(product)