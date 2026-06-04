# #Create and access a list 
# my_list =[]
# for i in range(1,21):
#     my_list.append(i)
# print(my_list)
# print(my_list[0:5])  # Accessing the first five elements
# print(my_list[5:10]) # Accessing the next five elements
# print(my_list[-5:]) # Accessing the last five elements
# print(my_list[::2]) # Accessing every second element

# print(my_list[1:-1]) # Accessing all elements except the first and last

# squares = [x**2 for x in range(1,11)]
# print(squares)

# even_numbers = [x%2 == 0 for x in my_list]
# print(even_numbers)

# # print even numbers from my_list
# even_numbers = [x for x in my_list if x % 2 == 0]
# print(even_numbers)

#Create a list of random numbers and sort it
import random
random_numbers = [random.randint(1, 100) for _ in range(10)] 
print("Random numbers:", random_numbers)
random_numbers.sort()
print("Sorted random numbers:", random_numbers)

students = [
    {'name': 'Alice', 'score': 88},
    {'name': 'Bob', 'score': 72},
    {'name': 'Charlie', 'score': 95},
    {'name': 'David', 'score': 65},
    {'name': 'Eve', 'score': 78}
]
# # Sort students by score in descending order
# sorted_students = sorted(students, key=lambda x: x['score'], reverse=True)
# print("Students sorted by score (descending):")

#Sort student score without using lambda function
def get_score(student):
    return student['score']

sorted_students = sorted(students, key=get_score, reverse=True)
print("Students sorted by score (descending) without using lambda:")
for student in sorted_students:
    print(student)

list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c', 'd', 'e']
zipped = list(zip(list1, list2)) #zip function takes two or more iterables and returns an iterator of tuples, where the i-th tuple contains the i-th element from each of the input iterables. The returned iterator stops when the shortest input iterable is exhausted.
print(zipped)

#flaten a list of lists
def flatten_list(nested_list):
    flat_list = [item for sublist in nested_list for item in sublist]
    return flat_list

nested_list = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
flattened = flatten_list(nested_list)
print("Original nested list:")
print(nested_list)
print("Flattened list:")
print(flattened)