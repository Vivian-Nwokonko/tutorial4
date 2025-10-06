#eg of a while loop illustration to determine a prime nmber

x = 1
while x < 20:
    if x / 1 == x and x % x == 1:
        print(f"{x} is prime")
    else:
        print(f"{x} is not a prime")    
    x += 1

# print(x)