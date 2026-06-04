# #importing python math module to use the sqrt function
# # import math
# # print(math.sqrt(169))

# #### use of 'from' keyword to import specific functions from a module
# from math import sqrt,pi
# print(sqrt(169))
# print(pi)

# ### use of 'as' keyword to give an alias name to the module or function
# from math import sqrt as square_root
# print(square_root(169))

# import numpy as np
# print(np.sqrt(169))
# print(np.array([1,4,9,16,25]))

# # Create a custom module named 'mymodule' and import it in another file
# #__init__.py file is required to make the folder a package and to import the module from that package
# # from mymodule import greet
# # greet(" Manish")

# import random
# print(random.randint(1,100))
# print(random.choice(['apple', 'banana', 'cherry', 'date', 'fig', 'grape']))

# import datetime as dt
# now = dt.datetime.now()
# print("Current date and time:", now)

# import os
# print(os.getcwd())  # Get the current working directory
# #print(os.listdir())  # List files and directories in the current directory
# os.mkdir('packages')  # Create a new directory named 'packages'
# os.rename('packages', 'my_packages')  # Rename the directory to 'my_packages'

# #Using the sys module to get information about the Python version and platform
# import sys
# print("Python version:", sys.version)
# print("Platform:", sys.platform)

# #Using the shutil module to copy and move files
# import shutil
# shutil.copy('assignment5.py', 'assignment5_copy.py')  # Copy a file
# shutil.move('assignment5_copy.py', 'assignment5_moved.py')  # Move the file to a new location

#Data Serialization using json module
# import json
# data = {
#     "name": "Manish",
#     "age": 30,
#     "city": "New Delhi"
# }
# json_data = json.dumps(data)
# print(json_data)
# print(type(json_data)) #dictionary is converted to string

# #Converting JSON string back to Python dictionary
# python_data = json.loads(json_data)
# print(python_data)
# print(type(python_data)) #string is converted back to dictionary

# import csv  
# with open('data.csv', mode='w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerow(['Name', 'Age', 'City'])#adding data in the form of list to the csv file
#     writer.writerow(['Manish', 30, 'New Delhi'])
#     writer.writerow(['Reena', 27, 'Mumbai'])
#     writer.writerow(['Amit', 35, 'Bangalore'])

# with open('data.csv', mode='r') as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)


# #datetime
# from datetime import datetime, timedelta
# now = datetime.now()
# print("Current date and time:", now)

# #Adding 7 days to the current date
# future_date = now + timedelta(days=7)
# print("Date after 7 days:", future_date)

# yesterday = now - timedelta(days=1)
# print("Yesterday's date:", yesterday)


# #timezone handling using pytz module
# import pytz
# utc_now = datetime.now(pytz.utc)
# print("Current UTC date and time:", utc_now)

# #time
# import time
# print("Current time in seconds since the epoch:", time.time())
# print("Current local time:", time.localtime())
# time.sleep(2)  # Pause the program for 2 seconds
# print("Program resumed after 2 seconds.")   

#regex
import re

pattern= r'\d+' # matches one or more digits
text="There are 123 apples and 456 oranges."
match= re.search(pattern,text)
print(match.group()) # prints the first match found in the string

matches = re.findall(pattern, "The price is 100 dollars and 50 cents.")
print("Numbers found in the string:", matches)


text = "The rain in Spain stays mainly in the plain."   
pattern = r'\b\w+ain\b'  # Matches words ending with 'ain'
matches = re.findall(pattern, text)
print("Words ending with 'ain':", matches)