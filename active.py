# Ask the user for a character
ch = input("Enter a character: ")

# Make sure the user enters only one character
if len(ch) != 1:
    print("Please enter only one character.")
else:
    # Check if it's an alphabet letter
    if ch.isalpha():
        print("It is an alphabet letter.")
    else:
        print("It is NOT an alphabet letter.")
 