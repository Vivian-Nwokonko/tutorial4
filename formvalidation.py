#for loop

# a little look into how form validation works

users = [] #--  first you create an empty loop or lsit .then the usern
#and passw is what you want to be contained in the empty list created above
usern = "theola"
passw = "1234"

for x in range(3): #it means it shoulsd ask for the username and password 
  #3 times
    username = input("Enter username")
    password = input("Enter password")

    if username != usern or password != passw:
    #if username is  not equal or same as usern OR password is not equal 
      #or same as passw 
   
   #the next line of code is us creating a dictionary. AS IN IF THE
      # USERNAME AND password is not equal to theola and 1234 respectively. lets say the person types another username and password. then it should create an account for the person
      user = {} #first you create an empty dictionary. then the set of 
      #codes that follows is what you want to be contained in the dictionary
      user["name"] = username
      user["password"] = password
      users.append(user) #this means append or add user to users
      print(f"Account created succesfully")
    #break

    else:
      print(f"{username} logged in succesfully") 

print(users) #this will print out all the username and password that was  created