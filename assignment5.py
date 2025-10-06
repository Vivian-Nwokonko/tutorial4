#find the largest number in a list using for loop

numlist = [2, 5, 6, 24, 250, 100, 67, 48, 96, 101]

largest = 0

for i in numlist:
    if i > largest:
        largest = i
print (f"{largest} is the largest number")