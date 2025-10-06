#adding elements to a list using while loop

fruits = [] #first when you want to add something to a loop you have to 
#create an empty list

while len(fruits) < 5:
    item = input ("Enter fruit: \t")
    fruits.append(item)
else:
    print("Can only occupy 5 fruits in the list")
    print(fruits)