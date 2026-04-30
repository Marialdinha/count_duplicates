# Creator: Marialda Cabral
# This function counts only the number of letters in the string

# ==========================================
# Import
# ==========================================
import string

# ==========================================
# FUNCTION
# ==========================================
def count_letters(s):
    if not s:
        return 0
    
    first_char = s[0]
    

    # This will only be True for standard A-Z and a-z
    if first_char in string.ascii_letters:
        return 1 + count_letters(s[1:])
    else:
        return count_letters(s[1:])

# ==========================================
# MAIN EXECUTION
# =========================================

# Prompt the user for input 
while True:
    raw_data = input("\nType anything you want or quit exit: ").strip()

    if raw_data.lower() == 'quit':
        break

    result = count_letters(raw_data)

    print(f"result: {result}")
