# #Set Assignment
# my_set=set()
# for i in range(1,11):
#     my_set.add(i)
# print(my_set)

# my_set.add(11)
# print(my_set)

# my_set.remove(5)
# print(my_set)

# #Set operations
set1 = {1, 2, 3, 4, 5}
set2 = {2,4,6,8,10}
union_set = set1.union(set2)
intersection_set = set1.intersection(set2)  
difference_set = set1.difference(set2)
symmetric_difference_set = set1.symmetric_difference(set2)
print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference:", difference_set)
print("Symmetric Difference:", symmetric_difference_set)
print(f"symmetric_difference_set: {set1 ^ set2 }") # ^ operator is used for symmetric difference

# set3={x for x in range(1,21) if x%2==0}
# print(set3)

set4={x**2 for x in range(1,11)}
print(set4)

#Set methods
set4.add(16)
set4.remove(25)
print(set4)

s = set(range(1, 6))
lst = list(s)
lst.append(6)
s = set(lst)
print(s)