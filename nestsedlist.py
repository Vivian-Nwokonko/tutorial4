#nested list contains a list inside another list

words = "apple"
char = input("Enter letter:")
vowels = "a,e,i,o,u"

if char in words: #first if
    if char in vowels:
        print (f"{char} in words and in vowels")
    else:
        print(f"{char} is in words but not a vowel")
        
        #the second else will only run if te first if is 
        #not valid
else:
    print(f"{char} is not in words")
