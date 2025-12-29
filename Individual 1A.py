# Language: Python
# Developed using Thonny IDE
# Author: Aaron Little
# Date: January 26, 2025
# Class: CS 4500
# Description: This program prompts the user to enter a last name, first name, and a positive integer N.
# The program prints out N lines of last name, first name formatted correctly. The program validates the
# input and provides specific error messages if the input is incorrect. 
# It ensures that names follow certain rules and that the integer N is within a valid range.
# Central Data Structures: 
# - The program uses strings to store names and an integer to store the repetition count.
#
# No external files or sources were used for this program.
# To run the program:
# 1. Ensure Python 3.x is installed on your system.
# 2. Save the program as 'program1A.py'.
# 3. Run the program using the command: python program1A.py

def get_name_input(prompt, is_first_name=True):
    """
    Prompts the user to input a name (either first or last) and validates the input based on specific rules:
    - The first character must be uppercase, and the rest must be lowercase.
    - First names cannot contain hyphens.
    - Last names may contain a hyphen but only between two alphabetic characters.
    - No spaces or special characters are allowed.
    
    :param prompt: The message displayed to the user to input a name.
    :param is_first_name: A boolean flag to determine if the input is for a first name.
    :return: A valid name string entered by the user.
    """
    while True:
        name = input(prompt).strip()  # Get input and remove leading/trailing whitespace
        
        if not name:
            print("You cannot leave the input empty. Please enter a valid value.")
            continue

        if ' ' in name:
            print("Names cannot contain spaces. Please enter a valid name.")
            continue

        if not name[0].isupper():
            print("The first letter must be uppercase.")
            continue

        if not name[1:].islower():
            print("All characters after the first must be lowercase.")
            continue

        if any(c not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ-" for c in name):
            print("Names must contain only alphabetic characters and a hyphen (if allowed).")
            continue

        if is_first_name and '-' in name:
            print("First names cannot contain hyphens.")
            continue

        if not is_first_name and '-' in name:
            parts = name.split('-')
            if len(parts) != 2 or not parts[0].isalpha() or not parts[1].isalpha():
                print("Hyphens in last names must be between two alphabetic characters.")
                continue

        return name


def get_integer_input(prompt, min_value, max_value):
    """
    Prompts the user to input an integer and validates that it falls within the specified range.

    :param prompt: The message displayed to the user to input a number.
    :param min_value: The minimum allowable value for the input.
    :param max_value: The maximum allowable value for the input.
    :return: A valid integer entered by the user.
    """
    while True:
        user_input = input(prompt).strip()
        
        if not user_input:
            print("You cannot leave this input empty. Please enter a valid integer.")
            continue
        
        if not user_input.isdigit():
            print("Invalid input. You must enter a numeric integer value.")
            continue

        number = int(user_input)

        if number < min_value:
            print(f"The number must be greater than or equal to {min_value}.")
        elif number > max_value:
            print(f"The number must be less than or equal to {max_value}.")
        else:
            return number


def main():
    """
    Main function that drives the program:
    - Explains the program to the user.
    - Prompts for and validates the last name, first name, and an integer.
    - Outputs the formatted name "LastName, FirstName" N times based on the integer provided.
    """
    print("This program prompts you for a last name, a first name, and a positive integer.")
    print("It will then output the last name and first name in the format 'LastName, FirstName' N times, where N is the integer you provide.")
    input("Press ENTER to continue...")  # Pause to allow the user to proceed

    # Prompt the user to enter their last name and validate the input
    last_name = get_name_input("Enter your last name (alphabetic characters, hyphen allowed if hyphenated): ", is_first_name=False)

    # Prompt the user to enter their first name and validate the input
    first_name = get_name_input("Enter your first name (alphabetic characters only, no hyphens): ", is_first_name=True)

    # Prompt the user to enter a positive integer within the range 1 to 100
    n = get_integer_input("Enter a positive integer N (1-100): ", 1, 100)

    # Display the entered values and print the formatted name N times
    print(f"\nYou entered: {first_name} {last_name} (N = {n})")
    for _ in range(n):  # Loop N times
        print(f"{last_name}, {first_name}")

    # Pause before exiting the program
    input("\nPress ENTER to end the program.")


# Ensure the program runs only if executed as the main script
if __name__ == "__main__":
    main()