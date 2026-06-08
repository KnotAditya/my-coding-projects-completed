print("LEAP YEAR CHECKER:") #title
Year = int(input("year:")) #I used int so the user inputs a number

if Year >=1000 and Year <= 4000: #if the number is inbetween 1000 and 4000 it will run the commands below
    if((Year % 400 == 0) and  (Year % 100 != 0) or  (Year % 4 == 0)): # if the number is divisible by 4 then it is a leap year
        print("it is a leap year")
    else: # if it is not divisible by 4 it will run this command 
        print("it is not a leap year")
else: # if the number is not inbetweeen 1000 and 4000 it will run the command below
    print("incorrect please try again")