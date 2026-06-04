def my_print(n):
    if n<40:
        return print("Terrific") # return exit the function and prevent the further code execution
    if n<80:
        return("Pass")
    else:
        return("Great")


print(my_print(25))

