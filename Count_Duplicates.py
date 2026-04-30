# Creator: Marialda Cabral
# This application counts and prints all duplicated characters in a string
# Also, it has a function that counts only letters (To answer question #3)


# ==========================================
# FUNCTIONS
# ==========================================

#-----
# This function stores character counts
#-----
def store_and_count_characters(text):
    # Creating dictionary 
    tally = {}   

    # Storing characters and their counts
    for char in text:
        tally[char] = tally.get(char, 0) + 1

    # Sort the dictionary alphabetically by its keys
    sorted_tally = dict(sorted(tally.items()))           
               
    return sorted_tally

#-----
# This function prints repeated characters
#-----
def print_repeating_chars(tally_dic):

    # Printing duplicated, triplicated, quadruplicated, ..... characters
    # In the context of finding characters in a string, "duplicated" does not strictly mean occurring exactly twice.
    # It means "occurring more than once" (a frequency of 2 or greater).

    print("\n*** R E S U L T S ***")

    # Set duplicate flag to False 
    found_duplicates = False
    
    for char, count in tally_dic.items():

        #check if character duplicates (twice or more)
        if count > 1:

            # Set duplicate flag to True 
            found_duplicates = True
            
            if char == " ":
                print(f"Spaces : {count}")
            else:
                print(f"'{char}'    : {count}")

                
    if not found_duplicates:
        print("NO DUPLICATIONS")
        
    print(" ")

#-----
# This function answers question #3: How to count just letters
#-----
def store_and_count_letters_only(text):
    # Creating dictionary 
    tally = {}   

    # Storing letters and their counts
    for char in text:

        ascii_val = ord(char)
        
        if (65 <= ascii_val <= 90) or (97 <= ascii_val <= 122):
            tally[char] = tally.get(char, 0) + 1

    # Sort the dictionary alphabetically by its keys
    sorted_tally = dict(sorted(tally.items()))           
               
    return sorted_tally

     
# ==========================================
# MAIN EXECUTION
# ==========================================

try:
    
    print("\n************************************************************")
    print("        Welcome! Type 'quit' at any time to exit ")
    print("************************************************************\n")

    print("***************************************************************")
    print("Give me an input, and I will check for duplicates and beyond...")
    print("***************************************************************\n")

    # Asking user if they want to count only letters (if no, all characters will be counted)
    while True:
        # Ask for input and convert it to lowercase to avoid case-sensitivity issues
        only_letters = input("Do you want to count only letters? (yes, no, or quit):").strip().lower()

        # Checking for 'quit' 
        if only_letters == 'quit':
            print("Exiting the program. Goodbye!")
            quit()

        # Checking if the input is one of two options
        elif only_letters == 'yes' or only_letters == 'no':
            break  # Exit the loop, the answer is valid
        else:
            # Give an error message if one typed something else
            print("Invalid input. Please type exactly 'yes', 'no', or quit.")
            
    
    # Prompt the user for input 
    while True:
        raw_data = input("\nType anything you want (remember, quit exits): ").strip()

        if raw_data.lower() == 'quit':
            break

        if only_letters == 'yes':
            tally_results = store_and_count_letters_only(raw_data)
        else:
            tally_results = store_and_count_characters(raw_data)

        print_repeating_chars(tally_results)


    print("\n*****************************************")
    print("               Goodbye!")
    print("*****************************************\n")


except (KeyboardInterrupt, EOFError):
    # Catch manual termination signals (Ctrl+C or Ctrl+D/Z).
    # This prevents Python from printing an ugly error traceback to the terminal 
    # if the user decides to abruptly kill the program instead of typing 'quit'.
    # This catches Ctrl+C or Ctrl+D/Ctrl+Z
    print("\n\nProgram interrupted by the user, Goodbye!")
    
except Exception as e:
    # This is a "catch-all" for any other unexpected errors
    print(f"\nAn unexpected error occurred: {e}")
    

