#tortoise and hare race simulation.
#write a program to simulate the race between tortoise and hare. the movement of both animals will be done
#by the addition of two generated random numbers. key things to note . use the random module for the generation
#of numbers. both animals should start from point zero. if the addition of the numbers gives an even result , add 5 to tortoise
#an 15 to hare. if its odd, add 5 to tortoise and 10 to hare. if its odd and also between 11 and 17, minus 5 from hare.
#finish line is 500points. print outposition of each animal at different intervals. declare the winner when he animal has reached 500points


#answer

#first of all we were told to use two generated random numbers by using random module. so its done like this

import random
tortoise = 0
hare = 0

dice1 = random.randit(1, 6)
dice2 = random.randit(1, 6)
sundice = dice1 + dice2


if sundice % 2 == 0:
    if tortoise >= 500:
        print("Tortoise is the winner")
        break
    else:
        tortoise += 5

    if hare >= 500:
        print("Hare is the winner")
        break
    else:
        hare += 15

else:
    if tortoise >= 500:
        print("Tortoise is the winner")
        break
    else:
        tortoise += 5

    if hare >- 500:
        print("Hare is the winner")
        break
    else:
        hare += 10

print(f"Tortoise ia at position {tortoise} meters")
print(f"hare is at position {hare} meters")
