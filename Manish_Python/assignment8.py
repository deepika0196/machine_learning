# #File Operations
# # Read a file and print its contents
# with open('data.csv', 'r') as file:
#     contents = file.read()
#     print(contents)

# # Read a file line by line
# with open('example.txt', 'r') as file:
#     for line in file:
#         print(line.strip())  # Remove leading/trailing whitespace

# # Write to a file
# with open('output.txt', 'w') as file: # 'w' mode will create a new file or overwrite an existing file
#     file.write("This is a new file created using Python.\n")
#     file.write("It contains multiple lines of text.\n")

# # Append to a file
# with open('output.txt', 'a') as file: # 'a' mode will append to the existing file
#     file.write("This line is appended to the existing file.\n") 
#     file.write("Appending another line to the file.\n")


# #Adding multiple lines to a file using writelines()
# lines = ["First line\n", "Second line\n", "Third line\n"]
# with open('output.txt', 'a') as file:  
#     file.writelines(lines)

# #check if file exists before reading
# import os   
# if os.path.exists('output.txt'):
#     with open('output.txt', 'r') as file:
#         contents = file.read()
#         print(contents)

## Binary file operations

# with open('example.bin', 'wb') as file:  # 'wb' mode for writing binary data
#     file.write(b'\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09')  # Write some binary data

# with open('example.bin', 'rb') as file:  # 'rb' mode
#     binary_data = file.read()
#     print(binary_data[:100])  # Print the first 100 bytes of the binary file

# #Counting the number of lines, words and characters in a file
# with open('example.txt', 'r') as file:
#     contents = file.read()
#     lines = contents.splitlines()
#     words = contents.split()
#     characters = len(contents)
#     print(f"Lines: {len(lines)}, Words: {len(words)}, Characters: {characters}")

#Writing a file and then reading it back to verify the contents
# with open('test.txt', 'w+') as file: # 'w+' mode allows us to write and read from the same file
#     file.write("This is a test file.\n")
#     file.write("It is used to verify the contents after writing.\n")    
 
#     #file.seek(0)  # Move the file pointer to the beginning of the file
#     contents = file.read()
#     print(contents)

import os 
# #List files and directories in the current working directory
current_directory = os.getcwd()
# print(f"Current working directory: {current_directory}")
# files_and_directories = os.listdir(current_directory)
# print("Files and directories in the current working directory:", files_and_directories)

#join paths to create a new file path
path_to_new_file = os.path.join(current_directory, 'package')
print(f"Path to the new file: {path_to_new_file}")

#is.file() and isdir() to check if a path is a file or a directory
if os.path.isfile(path_to_new_file):
    print(f"{path_to_new_file} is a file.")
elif os.path.isdir(path_to_new_file):
    print(f"{path_to_new_file} is a directory.")    
else:
    print(f"{path_to_new_file} does not exist.")


#os.path.exists(path_to_new_file)
if os.path.exists(path_to_new_file):
    print(f"{path_to_new_file} exists.")    
else:
    print(f"{path_to_new_file} does not exist.")

#Getting absolute path of a file
absolute_path = os.path.abspath('example.txt')
print(f"Absolute path of 'example.txt': {absolute_path}")







