#if, else statements are used in making decisions in coding. 
#tey are known as conditional statements

#if is usually the first statement
#else is the second statement. else means that if the IF statement does 
#not work then te ELSE Statement should run
#elif is used after you must have used an if statement and then you want 
#to place an else statement that will run wit an if condition


if...:
    pass
else:
    pass

#input is still thesame thing as print

#example:

num1= int(input("Enter number 1: "))
num2= int(input("Enter second number: "))

#int means integer. that is whatever that is within the input bracket
# should be an integer. integers are whole numbers

total = num1 + num2

if total % num2 == 0:
#divide total by num2 and then know whether there is a remainder that is 
    #what the % sign does
#then whatever value you obtain compare the value to know whether its a
    # fraction or is equal to 0 that is what the double equal to sign
    # is for ==

#or it means if total is divisible by num2 without a remainder
    print(f"{total} is divisible by {num2}")
else:
    print("not divisible")


    #please check on conditional2.py to see another version of the
    # illustration where the result obtained is not divisible 


