"""
Delimiter symmetry checker using stack.

This module checks if delimiters (parentheses, brackets, braces) in a string
are properly balanced and symmetric.
"""


def is_symmetric(input_string: str) -> tuple[bool, str]:
    """
    Check if delimiters in a string are symmetric and properly paired.
    
    This function uses a stack to track opening delimiters and ensures
    that each closing delimiter matches the most recent opening delimiter.
    
    Args:
        input_string: The string containing delimiters to check
        
    Returns:
        A tuple containing:
        - bool: True if delimiters are symmetric, False otherwise
        - str: Description message ("Symmetric" or "Asymmetric")
    """
    stack = []
    opening_delimiters = {'(': ')', '[': ']', '{': '}'}
    closing_delimiters = {')', ']', '}'}
    
    for char in input_string:
        if char in opening_delimiters:
            stack.append(char)
        elif char in closing_delimiters:
            if not stack:
                return False, "Asymmetric"
                
            last_opening = stack.pop()
            
            if opening_delimiters[last_opening] != char:
                return False, "Asymmetric"
    
    if stack:
        return False, "Asymmetric"
        
    return True, "Symmetric"


def main():
    """
    Main function to test delimiter checker with user input.
    """
    print("Delimiter Symmetry Checker")
    print("Enter 'exit' to quit")
    print()
    
    test_cases = [
        "( ){[ 1 ]( 1 + 3 )( ){ }}",
        "( 23 ( 2 - 3);",
        "( 11 }"
    ]
    
    print("Example test cases:")
    for test in test_cases:
        is_sym, message = is_symmetric(test)
        print(f"{test}: {message}")
    print()
    
    while True:
        user_input = input("Enter a string to check: ").strip()
        
        if user_input.lower() == 'exit':
            print("Exiting program...")
            break
            
        if not user_input:
            print("Please enter a non-empty string\n")
            continue
            
        is_sym, message = is_symmetric(user_input)
        print(f"{user_input}: {message}\n")


if __name__ == "__main__":
    main()
