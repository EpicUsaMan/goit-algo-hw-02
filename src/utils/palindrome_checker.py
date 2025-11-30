"""
Palindrome checker using deque.

This module provides functionality to check if a string is a palindrome
using a double-ended queue (deque).
"""

from collections import deque


def is_palindrome(input_string: str) -> bool:
    """
    Check if a string is a palindrome using deque.
    
    This function is case-insensitive and ignores spaces. It compares
    characters from both ends of the string moving towards the center.
    
    Args:
        input_string: The string to check for palindrome property
        
    Returns:
        True if the string is a palindrome, False otherwise
    """
    cleaned_string = ''.join(input_string.lower().split())
    
    char_deque = deque(cleaned_string)
    
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
            
    return True


def main():
    """
    Main function to test palindrome checker with user input.
    """
    print("Palindrome Checker")
    print("Enter 'exit' to quit")
    print()
    
    while True:
        user_input = input("Enter a string to check: ").strip()
        
        if user_input.lower() == 'exit':
            print("Exiting program...")
            break
            
        if not user_input:
            print("Please enter a non-empty string\n")
            continue
            
        result = is_palindrome(user_input)
        
        if result:
            print(f"'{user_input}' is a palindrome\n")
        else:
            print(f"'{user_input}' is NOT a palindrome\n")


if __name__ == "__main__":
    main()
