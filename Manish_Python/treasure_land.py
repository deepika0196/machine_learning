print("Welcome to the Treasure Island\nYour mission is to find treasure")

direction=input("Enter the direction in which you want to go ? left or right ")
if(direction == 'left'or direction == 'Left'):
    action=input("Enter the action you want swim or wait ? ")
    if(action == 'swim' or action == 'Swim'):
        door=input("Enter the color of door in which you want to enter red, blue or yellow ")
        if(door=='red' or door=='blue'):
            print("Game Over!")
        else:
            print("You win!!")
    else:
        print("Game Over!")
else:
    print("Gave Over!")
         

