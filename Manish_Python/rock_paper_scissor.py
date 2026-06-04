import random
my_input = int(input("What do you choose ? Type 0 for Rock, Type 1 for Paper and Type 2 for Scissors \n"))

rand_input = random.randint(0,2)
print("Computer's value",rand_input)
 
if my_input==0 and rand_input==2:
    print("You win!")
elif rand_input>my_input:
    print("You lose! ")
elif rand_input==my_input:
    print("Its draw!")
else:
    print("You typed an invalid number. You lose! ")

