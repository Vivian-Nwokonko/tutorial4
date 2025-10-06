#write a program to filter even and odd numbers from a list

numbers = [34, 500, 21, 33, 56, 27, 98, 41]
even = []
odd = []

for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        even.append(numbers[i])
    else:
        odd.append(numbers[i])
print(even)
print(odd)
