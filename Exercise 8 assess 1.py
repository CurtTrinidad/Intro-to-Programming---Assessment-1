#Exercise 8

# A list containing names
names = ["Jake", "Zac", "Ian", "Ron", "Sam", "Dave"]

# A function that has two parameters
def search_name(name_list, search_term):
    # Checks if the name is in the function (search_name)
    if search_term in name_list:
        # If the name is found this will print
        return f"{search_term} is found in the list."
    else:
        # If the name is not found this will print
        return f"{search_term} is not found in the list."
# Main part of the program that will start when the code is running
if __name__ == "__main__":
    # Will ask the user for input of which name he is trying to find
    user_input = input("Enter the name you want to search for: ")
    
    # This is where the input and function will be stored
    result = search_name(names, user_input)
    
    # This will print the result
    print(result)