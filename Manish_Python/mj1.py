#iterators
# An iterator is an object that implements the __iter__() and __next__() methods.
#  The __iter__() method returns the iterator object itself, and the __next__() method returns the next value from the sequence.
#  When there are no more items to return, __next__() raises a StopIteration exception.

#allow for efficient looping over large data sets without loading everything into memory at once.
# class TopTen:
#     def __init__(self):
#         self.num = 1

#     def __iter__(self): #__iter__ method makes the class an iterable
#         return self

#     def __next__(self): #__next__ method defines the behavior of the iterator
#         if self.num <= 10:
#             val = self.num
#             self.num += 1
#             return val
#         else:
#             raise StopIteration

# top_ten = TopTen()
# for number in top_ten:
#     print(number)

# my_list = [1, 2, 3, 4, 5]
# my_iter = iter(my_list) #iter() function returns an iterator object for the given iterable
# print(type(my_iter)) #next() function retrieves the next item from the iterator
# print(next(my_iter))
# print(next(my_iter))
# print(next(my_iter))
# print(next(my_iter))
# print(next(my_iter))


# try:
#     next(my_iter)
# except StopIteration:
#     print("No more items to iterate.")

class MyRange:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        else:
            self.current += 1
            return self.current - 1

# Test
for number in MyRange(1, 5):
    print(number)


