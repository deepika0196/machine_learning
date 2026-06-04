# #tuple operations 
# my_tuple = ()
# for i in range(1, 11):
#     my_tuple += (i,)
#     # my_tuple.append(i) #tuples are immutable, so we cannot use append method
# print(my_tuple)
# print(my_tuple[0:5])  # Accessing the first five elements
# print(my_tuple[0])
# print(my_tuple[-1]) # Accessing the last element
# print(my_tuple[::2]) # Accessing every second element
# print(my_tuple[1:-1]) # Accessing all elements except the first and last

# print(my_tuple[2:7]) # Accessing elements from index 2 to 6

nested_tuple= ((1, 2,3), (3, 4,5), (5, 6,7))
for i in nested_tuple:
    print(i) # Accessing each tuple in the nested tuple
print(nested_tuple[0]) # Accessing the first tuple
print(nested_tuple[1][2]) # Accessing the third element of the second tuple

concatenated_tuple = nested_tuple[0] + nested_tuple[1] + nested_tuple[2]
print(concatenated_tuple) # Output: (1, 2, 3, 3, 4, 5, 5, 6, 7)

string = "hello"
tpl = tuple(string)
joined_string = ''.join(tpl)
print(joined_string)

tpl = (1, 2, 2, 3, 4, 4, 4, 5)
unique_set = set(tpl) # A set is an unordered collection of unique elements. When we convert a tuple to a set, it removes any duplicate elements and only keeps one instance of each unique element. In this case, the tuple (1, 2, 2, 3, 4, 4, 4, 5) contains duplicate values (2 and 4), so when we convert it to a set, it will only keep one instance of each unique value, resulting in {1, 2, 3, 4, 5}.
print(unique_set)

nested_tpl = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)
for tpl in nested_tpl:
    for elem in tpl:
        print(elem) # Accessing each element in the nested tuple