#for loop

#what if you dont want a loop to start counting from zero 0. remember that
# for every range that you write it willl start counting from 0, 1,2,3

#below is an example of how to run such code that you dont want to 
#start counting from 0

for time in range (2, 10): #this means he code should tart counting from
      #2 and end in 10
    print(time)

    print("\n")

for time in range(2, 21, 2): #this means start from 2 to 21. with every 
      #2 interval. that is 2 4 6 8 10
        print(time)

        print("\n")

        #what if you want a code to stop implementing after it has 
        #executed its mission. that is when you use BREAK

for time in range(10):
      print(time)
      if time == 5: #tat is once time reaches or is equal to 5. 
            #the loop should stop executing
            break
                
print("\n")

for time in range(10): 
      if time == 5:
            continue #continue means stop at 5, skip that number and then 
      #continue to the next line.
      print(time)


      