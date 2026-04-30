# Creator: Marialda Cabral
# This function counts only the number of letters in the string


# ==========================================
# FUNCTION
# ==========================================
def count_letters(s):
    if not s:
        return 0
    
    first_char = s[0]
    ascii_val = ord(first_char)
        
    if (65 <= ascii_val <= 90) or (97 <= ascii_val <= 122):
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
