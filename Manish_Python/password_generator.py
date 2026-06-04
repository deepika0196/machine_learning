import random
letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers=['0', '1', '2', '3','4','5','6','7','8','9']
special_letters=['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+']

nr_letters=int(input("Enter how many letters required ?"))
nr_numbers=int(input("Enter how many numbers required ?"))
nr_special=int(input("Enter how many numbers required ?"))

# passwrd=""
# for i in range(nr_letters):
#     a=str(random.choice(letters))
#     passwrd+=a
# for j in range(nr_numbers):
#     b=str(random.choice(numbers))
#     passwrd+=b
# for k in range(nr_numbers):
#     c=str(random.choice(special_letters))
#     passwrd+=c
# print("Easy password",passwrd)

# k = random.randint(0, len(passwrd)); 
# rotated = passwrd[k:] + passwrd[:k]
# print("Hard password",rotated)

#Tutor way

passwrd=[]
for i in range(0,nr_letters):
    passwrd.append(random.choice(letters))
for i in range(0,nr_numbers):
    passwrd.append(random.choice(numbers))
for i in range(0,nr_special):
    passwrd.append(random.choice(special_letters))
hp=""
print(passwrd)
random.shuffle(passwrd)
print(passwrd)
for cht in passwrd:
    hp+=cht

print("Hard Password", hp) 
    

