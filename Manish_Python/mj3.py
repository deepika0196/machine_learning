#decorator
# def decorator(func):
#     def wrapper():
#         print("before function execution")
#         func()
#         print("after function execution")
#     return wrapper

# @decorator #this is the same as say_hello = decorator(say_hello)
# def say_hello():
#     print("Hello!")

# say_hello()




def uppercase(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

def exclaim(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result + "!"
    return wrapper

@uppercase
@exclaim
def greet(name):
    return f"Hello, {name}"

# Test
print(greet("Alice"))