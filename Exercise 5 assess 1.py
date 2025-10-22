#Exercise 5

# A dictionary containing the months and the number of days in each month
months = {
    1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30,
    7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

try:
    m = int(input("Enter the month, to get the number of days (1-12): ")) ## Ask the user to enter a month to get the number of days (Jan-Dec)
    if m == 2: #Check if the input is equivalent to 2 (for February)
        leap = input("Is it a leap year? (Yes or No): ").strip().lower() #Ask if it's a leap year and convert input to lowercase
        days = 29 if leap.startswith("y") else 28 #Set days to 29 if leap year starts with 'y', else 28
    else:
        days = months.get(m) #Get the number of days from the months dictionary
    
    print(f"Month {m} has {days} days.") if days else print("Invalid input!") #Print the result if days is valid, else print invalid input
except:
    print("Please enter a valid string data type.") #Handle exceptions and prompt for valid string input