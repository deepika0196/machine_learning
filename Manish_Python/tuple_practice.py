numbers=[1,2,3,4,5,6,7,8,9,10,10]
num= tuple(numbers)
print(num)
##################understanding count and index method of tuple#####################
print(num.count(10))
print(num.index(10))

########### Packing and Unpacking of tuple ############

a,b,*c=num
print(a)
print(b)
print(c)

def add_numbers(a, b, c):
    return a + b + c

numbers_tuple = (1, 2, 3) # A tuple containing three numbers
result = add_numbers(*numbers_tuple) # Unpacks the tuple into a, b, and c
print(result) # Output: 6

#####################################################
lst=[[1,2,3,4],[6,7,8,9],(1,"Hello",3.14,"c")]
lst[2][0:3]
print(lst[2][0:3])

nested_tuple = ((1, 2, 3), ("a", "b", "c"), (True, False))
for sub_tuple in nested_tuple:
    for item in sub_tuple:
        print(item,end=" ")
    print()

