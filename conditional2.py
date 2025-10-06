num4= int(input("Enter number 1: "))
num5= int(input("Enter second number: "))

#int means integer. that is whatever that is within the input bracket should be an integer. integers are whole numbers

total = num4 + num5

if total % num5 == 0:
#divide total by num2 and then know whether there is a remainder that is what the % sign does
#then whatever value you obtain compare the value to know whether its a fraction or is equal to 0 that is what the double equal to sign is for ==

    print(f"{total} is divisible by {num5}")
else:
    print("not divisible")


    #in this second example we decided to create two numbers which are 5 
    #and 2. when you add 5 and 2 it will give you 7. which is the total
    #unfortunately 7 is not divisible by 2.
    #therefore if the total is not divisible by num5 which is 7 divided 2. it should print..not divisible

