def is_valid_identifier(input_string):
    # Rule 1: Empty string is invalid
    if not input_string:
        return False
    
    # Rule 2: First character must be a letter or underscore
    first_char = input_string[0]
    if not (first_char.isalpha() or first_char == '_'):
        return False
    
    # Rule 3: Remaining characters must be letters, digits, or underscores
    for i in range(1, len(input_string)):
        char = input_string[i]
        if not (char.isalpha() or char.isdigit() or char == '_'):
            return False
            
    return True

def main():
    print("Regular Expression Validator")
    print("Pattern: ^[a-zA-Z_][a-zA-Z0-9_]*$ (Valid Identifier)")
    print("-" * 50)
    
    # Take input from the user
    test_string = input("Enter a string to validate: ")
    
    # Check validity and display result
    if is_valid_identifier(test_string):
        print(f"Result: '{test_string}' is a VALID identifier.")
    else:
        print(f"Result: '{test_string}' is an INVALID identifier.")

if __name__ == "__main__":
    main()