#generator

# def gen(n):
#     for i in range(n):
#         yield i
# g = gen(5)

# print(g)
# for value in g:
#     print(value)   

#generator functions allow us to create iterators in a more memory-efficient way. 
# Instead of generating all values at once and storing them in memory, a generator produces values on-the-fly as they are requested.
# This is particularly useful when dealing with large datasets or infinite sequences.
# In this example, the gen function generates numbers from 0 to n-1, yielding one value at a time when requested.

# def square_gen(n):
#     for i in range(n):
#         yield i**2

# print (type(square_gen(5))) # <class 'generator'>

# squares = square_gen(5)
# for value in squares:
#     print(value)

def fibonacci_gen(n): 
    a, b = 0, 1
    while True:
        yield a #yield statement allows the function to return a value and pause its execution, resuming from the same point when the next value is requested.
        a, b = b, a + b
fib = fibonacci_gen(10)
for _ in range(10):  
    num = next(fib)   #next() function retrieves the next value from the generator, which is the next number in the Fibonacci sequence.   
    print(num)