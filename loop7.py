for x in range(100): #100 means that you waant to print out for 100 people ie a lenght of 100
    student = input("enter studet name: ")
    maths = input("enter score in maths: ")
    eng = input("enter score in english: ")
    phy = input("enter score in physics: ")
    total = maths + eng + phy
    avg = total / 3 
    print(student, "Average is:", avg) 
    print("\n") #this line of code is used to create a space for
    #the next line of code to run