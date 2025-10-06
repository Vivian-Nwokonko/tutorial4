#application of random module

#Tortoise and hare race simulation
#write a program to simulate the race between tortoise and hare. The movement of this animals



import random



tortoise = 0
hare = 0

dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)
die = dice1 + dice2

for i in range(0, 500):
    if die % 2 == 0:
        tortoise += 10
        hare += 15
        print(f"tortoise is at position {tortoise} meters")
        print(f"hare is at position {hare} meters")
    
    elif die % 2 != 0:
        if die >= 11 and die <= 17:
            hare -= 5
        tortoise += 5
        hare += 15
        print(f"Tortoise ia at position {tortoise} metaers")
        print(f"hare is at position {hare} meters")

    if tortoise == 500 or tortoise > hare:
        print(f"tortoise won by {tortoise} points")
        print("race is over")
    elif hare == 500 or hare > tortoise:
        print(f"Hare won by {hare} points")
        print("race is over")