#Exercise 6

cpw = 12345 #The correct password
maxi = 5 #The maximum attempts
att = 0 #To track the number of attempts that starts at 0
while att < maxi: #A while loop that repeats as long as the attempts are less than the maximum. 
    try: #A try block to handle if there is a letter or wrong number entered in the input. Prevents the program from crashing.
        pw = int(input("Please Enter Your Password: ")) #Asks the user for input and converts it into an integer. It will crash if the input is not an integer. 
        if pw == cpw: #Checks if the input is the same as the variable for the correct password (cpw). The "==" is for equality comparison.
            print('You have entered the correct password!') #If the input is the same as cpw it will print this.
            break #This will make the program end, and will not loop anymore.
        else: #If the input is not correct then it will loop again.
            print('You have entered the incorrect password! Please try again!') #This will display if the input does not match the variable (cpw). And will inform the user that the input is incorrect.
            att += 1 #This will reduce the number of attempts remaining.
    except ValueError: #This will handle if the user inputs a string data type instead of an integer.
        print('Invalid input! Please enter a number.') #Displays a message telling the user to put in a integer data type.
        att += 1 #This will still count as a incorrect input and will reduce the attempts remaining.
else: #This will only run if the number of attempts is maxed out.
    print('Maximum attempts exceeded. Access denied. Ok Ra?') #This will tell the user that he has no more attempts and will deny access.