sub1 = int(input("Enter first score: "))
sub2 = int(input("Enter second score: "))
sub3 = int(input("Enter third score: "))
sub4 = int(input("Enter fourth score: "))
sub5 = int(input("Enter fifth score: "))

total = (sub1 + sub2 + sub3 + sub4 + sub5) // 5 

if total >= 70 and total <= 100:
 print(f"{total} is A")

elif total >= 60:
 print(f"{total} is B")

elif total >= 50:
 print(f"{total} is C")

elif total >= 40:
 print(f"{total} is D")

elif total >= 30:
 print(f"{total} is E") 

else:
 print("no grade")
