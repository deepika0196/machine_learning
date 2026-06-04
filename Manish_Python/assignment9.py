# #Exception Handling
# try:
#     num1 = int(input("Enter the first number: "))
#     num2 = int(input("Enter the second number: "))
#     result = num1 / num2
#     print(f"The result of {num1} divided by {num2} is: {result}")
# except ZeroDivisionError:
#     print("Error: You cannot divide by zero.")  
# except ValueError:
#     print("Error: Please enter valid integers.")
# except Exception as e:
#     print(f"An unexpected error occurred: {e}")
# else:
#     print("Division performed successfully.", result) #This block will execute if no exceptions were raised
# finally:
#     print("This block will always execute, regardless of whether an exception occurred or not.")


#file handling and exception handling together
try:
    with open('example.txt', 'r') as file:
        contents = file.read()
        a=b
        print(contents)
except FileNotFoundError:
    print("Error: The file was not found.")
except IOError:
    print("Error: An I/O error occurred while handling the file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    if 'file' in locals() or not file.closed:#locals() is a built-in function that returns a dictionary of the current local symbol table. We check if 'file' is in this dictionary to ensure that the file variable was defined (i.e., the file was successfully opened) before attempting to check if it's closed.
        file.close()
        print("File has been closed.")  # Ensure the file is closed if it was opened
    
