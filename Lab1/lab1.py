# Predefined sets for classification
KEYWORDS = {"int", "float", "char", "double", "if", "else", "while", "for", "return", "void", "include"}
DELIMITERS = {'{', '}', '(', ')', ';', ','}
OPERATORS = {'+', '-', '*', '/', '=', '<', '>', '!', '&', '|'}
DOUBLE_OPERATORS = {'==', '<=', '>=', '!=', '++', '--', '&&', '||'}

def generate_tokens(filename):
    tokens = []
    
    try:
        # Step 1: Open the input file
        with open(filename, 'r') as file:
            content = file.read()
            
        i = 0
        n = len(content)
        
        # Step 2 & 8: Read characters and repeat until end of file
        while i < n:
            char = content[i]
            
            # Ignore whitespace characters
            if char.isspace():
                i += 1
                continue
                
            # Step 6: Check for delimiters
            if char in DELIMITERS:
                tokens.append((char, "Delimiter"))
                i += 1
                continue
                
            # Step 5: Check for operators (including double operators)
            if char in OPERATORS:
                if i + 1 < n and (char + content[i+1]) in DOUBLE_OPERATORS:
                    tokens.append((char + content[i+1], "Operator"))
                    i += 2
                else:
                    tokens.append((char, "Operator"))
                    i += 1
                continue
                
            # Step 3: Check for Keywords or Identifiers
            if char.isalpha() or char == '_':
                lexeme = ""
                while i < n and (content[i].isalnum() or content[i] == '_'):
                    lexeme += content[i]
                    i += 1
                
                if lexeme in KEYWORDS:
                    tokens.append((lexeme, "Keyword"))
                else:
                    tokens.append((lexeme, "Identifier"))
                continue
                
            # Step 4: Check for Numbers
            if char.isdigit():
                lexeme = ""
                while i < n and (content[i].isdigit() or content[i] == '.'):
                    lexeme += content[i]
                    i += 1
                tokens.append((lexeme, "Number"))
                continue
                
            # Skip any unrecognized characters
            i += 1
            
        # Step 7: Display the stored tokens
        print(f"{'TOKEN':<15} | {'TYPE'}")
        print("-" * 30)
        for token, token_type in tokens:
            print(f"{token:<15} | {token_type}")
            
        return tokens

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

# Execute the function
if __name__ == "__main__":
    generate_tokens("File.txt")