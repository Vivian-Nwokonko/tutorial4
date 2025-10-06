#Data types

#strings -aything enclosed in a quote sign is a sting ""
#numbers - integers ie whole numbers
#floats = decimals or fractions
#boolean
#sets
#none
#complex
#mappings


#string
#examples

name = "Theola"
age = "23"

#how to capitalise a string

name.capitalize()
#how to make the first letter to be capitalised
print(name.capitalize())

#ow to make everything on upper case
print(name.upper())

#how to make everything lower case
print(name.lower())

#split puts everything into single words and then holds it in an array
print(name.split())

#how to use a split
fact = "i am a girl"

true = fact.split()
print(true)

#how to use join --join removes all the commas and returs the statemnt
# to full
x = " ".join(true) #you must give a space in between the "" so that 
#the words will come out with space in between
print(x)

#indexing in python =used in knowing the position of a particular statemnt in a variable

car = "Audi"

print(car[2]) #2 means print the second integer. and in integer you start 
#counting from 0,1,2 a is 0 u is 1 d is 2

#integers == from minus 1 to all the plus numbers

num1 = 34
num2 = 56 

plus = num1 * num2
print(plus)


#float
#float is any number that has a fraction or decimal point

dec = 21.56
#type is used to know what kind of a data type you are dealing
print(type(dec))

#sequences == there are two types of sequences and they are list and tuple

#list , tuple

#list = its a always has a square bracket[] to make it known its a list. 
#a list can constitute a number, boolean, another list or anything
#eg

newlist =["apple", 2, True, [1,2,4]]
print(newlist)

#how to change a particular data in a list. lets say you want to change
# TRUE to another word or number/ so the number 2 below implies the
# second word in a statement. remember integers start countin from 0 1 2 3
newlist[2] = "Teach"
print(newlist)

#len is used to determine the total length in a code. remember lengt 
#starts counting from 1 2 3
print(len(newlist))
#the word teach has a total length of 4. ie it has 4letters

#append is used for adding more items to a list

newlist.append("rice")
print(newlist)

#pop is used for removing ana item in a list

newlist.pop(3) #the 3 means you should remove the 3rd item in the list.
#remember in counting in integer you will start counting from 0 1 2 3. so 
#the 3rd item in the list is [1,2,4] and it will be removed
print(newlist)

#insert is used for adding into a list but it gives you the opportunity 
#to add at any part in the list

newlist.insert(3, "fufu") #which means add at the third position and put 
#the word fufu there
print(newlist)

#sort helps to arrange te list in alphabetical order
newlist2 = ["apple", "fufu", "rice" ]
newlist2.sort()
print(newlist2)

#tuples are introduced with parenthesis ()
#tuples can contain different data types
#tuples cannot be used for append, pop, insert etc

newtuple = (1, "apple", "ikenna", True)


#mappings

#dictionaries ---every dictionary contains a key and a value

newdict =  {
    "key": "value"  #evry dictionary is made up of a key and a value
}

student = {
    "name": "teola",  #the key here is name while the value is teola
    "age" : "24",
    "sex": "female",

}

#adding a new value to a dictionary

student["skin"] = "brown"
print(student)

#how to print out keys or values

print(student.keys())
print(student.values())

#how to add a list, dictionary etc inside a dictionary

student2 = {
     "name": "teola",
    "age" : "35",
    "sex": "male",
    "profile" : {
        "hobbies" : ["reading", "codi ng"]   #this is a list that has been added inside a dictionary
    }

}

print(student2)

#ow to join two dictionaries into a list

empty = [ ]
empty.append(student)
empty.append(student2)
print(empty)

#boolean -- used for true or false

#none -- used to indicate when there is an issue
non = None
print(type(non))

#complex --used for complex numbers. complex numbers could loook like 4j
comp = 10 + 4j
print(type(comp))


#concatenation is used to add two strings only . you can not concatenate
# a number to a string etc
str1 = "apples are delicious"
str2 = " fruits are juicy"

print(str1 + " " + str2) # the  space found between the inverted comma "" 
#is for keeping space between the two words that are now joined together

#Operators

#types

#arithimethic operators
#plus, minus , add

#assignment operators
#eg equal sign =

var = " "

#comparison operator== used in comparison two or more values

# == double equal sign is used to know if two variable are thesame
# or different. used to compare two variables
# <, > , ==, >=, 
# != --- this means not equal to

#logical operators
# and , or, not

 