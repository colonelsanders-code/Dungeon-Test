import random
import time

hp = 100
backpack = []
roll = random.randint(1, 100)



print("You wake up in a dark room")

time.sleep(1)

choice1 = input("you see a rusty sword. Type 'grab' or 'skip':").lower()
if choice1 == "grab":
    has_sword = True
    save(chapter, has_sword)
    print("You grab the sword")
elif choice1 == "skip":
    has_sword = False
    save(chapter, has_sword = False)
    print("You ignore the sword")

else:
    print("You panicked and did nothing-leaving the sword behide")


time.sleep(1.5)

    

print("guard turns the corner and spots you")
choice2 = input("Do you 'fight' or 'run'?").lower()

if choice2 == "fight":
    if has_sword:
        print("you beat the guard with your sword and escaped Game Over")
        
    elif has_sword == False:
        print("You tried fighting bare-handed and got caught Game Over")
    elif choice2 == "run":
     print("you sprinted past him and escaped Game Over")
     
    else:
        print(f"Instead of running, you stond there and tried to'{choice2}'")
        print("The guard stared in confusion and locked you up Game Over")

