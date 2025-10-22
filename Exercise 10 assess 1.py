#Exercise 10

# This function checks if the given number is even or odd
def check_even_odd(num):
    # If the remainder when num is divided by 2 is 0 then num is even
    if num % 2 == 0:
        # Will print that the number typed in is even
        return f"{num} is even."
    else:
        # If it is not even then it will automatically print that it is odd
        return f"{num} is odd."

# Main function that is the entry point for the program
def main():
    try:
        # Asks the user to type in a number
        n = int(input("Enter a number: "))
        # Will call the function above with the input of the user and will print the result
        print(check_even_odd(n))
    # If the user puts in a different data type the ValueError will run
    except ValueError:
        # Will print a message to the user to enter a number
        print("Please enter a valid number!")

# A conditional statement that checks if the program is being run directly
if __name__ == "__main__":
    # Will trigger the start of the main function, and it handles the input from the user and will check if its even or odd
    main()