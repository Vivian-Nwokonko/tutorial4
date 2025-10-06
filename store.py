#for loop

#code to write ad return specific products and their prices

#first we create a dictionary
goods = {
    "shoe" : f"$40",
    "book" : f"$50",
    "yam" : f"$100",
    "bag" : f"$30",
    "laptop" : f"$200"
}

for key, value in goods.items():  #key, value must be implemented if you
    # want the code to run. also .items must be written for the code
    # to run
    user = input("Enter product: ")
    if user in goods:
        print(f"{user} price is {goods[user]} ")
        break #this is used to stop a loop from running after it must
    # have seen what it was looking for
    else:
        print("Invalid Input")
        break
