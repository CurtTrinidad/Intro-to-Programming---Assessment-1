#Exercise 3

#Asks the user for their full name
n=(input("Type in your full name: "))
#Asks the user for their hometown
h=(input("Type in your hometown: "))

#Using the while loop keeps it going until the user has put a valid number
while True:
    #Asks the user to type in his age
    a=(input("Enter how old you are (Please enter a valid number!): "))
    #Checks if the input value is valid and checks if it is true
    if a.isdigit():
        #Converts the input of the user's age into a numerical value
        a=int(a)
        #Ends the loop
        break
    #If the statement above is false
    else:
        #this will print when it is false and displays the message
        print('The input you have typed is invalid. Please enter a valid numerical value.')
        #This will continue the loop until the valid numerical value is typed in
        continue

#A dictionary where the information is stored
ui={'Name': n,
    'Hometown': h,
    'Age': a}

#This will print the values entered on different lines using a single print statement
print('Name:', ui['Name'], '\nHometown:', ui['Hometown'], '\nAge:', ui['Age'])