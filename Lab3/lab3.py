def remove_left_recursion(grammar):
    new_grammar = {}
    
    for non_terminal, productions in grammar.items():
        recursive = []
        non_recursive = []
        
        # Step 3: Separate productions into recursive and non-recursive
        for prod in productions:
            if prod.startswith(non_terminal):
                # Remove the non-terminal from the start to get alpha
                recursive.append(prod[len(non_terminal):])
            else:
                non_recursive.append(prod)
        
        # Step 6-8: Apply transformation if left recursion exists
        if recursive:
            new_non_terminal = non_terminal + "'"
            
            # A -> beta A'
            new_grammar[non_terminal] = [beta + new_non_terminal for beta in non_recursive]
            
            # A' -> alpha A' | epsilon
            new_grammar[new_non_terminal] = [alpha + new_non_terminal for alpha in recursive] + ['ε']
        else:
            # Step 5: No change needed
            new_grammar[non_terminal] = productions
            
    return new_grammar

def print_grammar(grammar):
    for non_terminal, productions in grammar.items():
        rules = " | ".join(productions)
        print(f"{non_terminal} -> {rules}")

def main():
    # Example 1: Standard arithmetic expression grammar
    print("=" * 50)
    print("EXAMPLE 1: Arithmetic Expressions")
    print("=" * 50)
    
    grammar_1 = {
        'E': ['E+T', 'T'],
        'T': ['T*F', 'F'],
        'F': ['(E)', 'id']
    }
    
    print("\nOriginal Grammar:")
    print_grammar(grammar_1)
    
    output_grammar_1 = remove_left_recursion(grammar_1)
    
    print("\nGrammar after Removing Left Recursion:")
    print_grammar(output_grammar_1)
    
    
    # Example 2: Grammar with multiple recursive and non-recursive productions
    print("\n" + "=" * 50)
    print("EXAMPLE 2: Multiple Productions")
    print("=" * 50)
    
    grammar_2 = {
        'S': ['Sa', 'Sb', 'a', 'b'],
        'A': ['Ac', 'd']
    }
    
    print("\nOriginal Grammar:")
    print_grammar(grammar_2)
    
    output_grammar_2 = remove_left_recursion(grammar_2)
    
    print("\nGrammar after Removing Left Recursion:")
    print_grammar(output_grammar_2)
    print("=" * 50)

if __name__ == "__main__":
    main()