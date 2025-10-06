#while loop illustrations
 #find the factorial of a number
#factorial of 5 is 5 times 4 times 3 times 2 times 1

num =int(input("Enter a number: "))

counter = 0
factorial = 1

while counter < num:
    counter += 1
    factorial *= counter
print(factorial)


print("\n")

#check if a number is prime using for loop

num = int(input("Enter number: "))

for i in range (2, int(num/2) + 1):
    if num % i == 0: #ie if num is divisible by i .\ == 0 means without a remainder
        print(f"{num} is not a prime number")
        break
else:
    print(f"{num} is a prime number")

print("\n")

