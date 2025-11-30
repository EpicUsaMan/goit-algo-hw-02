"""
Tests for palindrome_checker module.
"""

import sys
import os
from io import StringIO
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from utils.palindrome_checker import is_palindrome, main


def test_simple_palindrome_odd_length():
    """Test palindrome with odd number of characters."""
    assert is_palindrome("racecar") is True


def test_simple_palindrome_even_length():
    """Test palindrome with even number of characters."""
    assert is_palindrome("noon") is True


def test_not_palindrome():
    """Test string that is not a palindrome."""
    assert is_palindrome("hello") is False


def test_single_character():
    """Test single character is a palindrome."""
    assert is_palindrome("a") is True


def test_empty_string():
    """Test empty string is considered a palindrome."""
    assert is_palindrome("") is True


def test_palindrome_with_spaces():
    """Test palindrome with spaces (spaces should be ignored)."""
    assert is_palindrome("race car") is True


def test_palindrome_case_insensitive():
    """Test that palindrome check is case insensitive."""
    assert is_palindrome("Racecar") is True
    assert is_palindrome("RaceCar") is True


def test_palindrome_with_spaces_and_mixed_case():
    """Test palindrome with both spaces and mixed case."""
    assert is_palindrome("A man a plan a canal Panama") is True


def test_not_palindrome_with_spaces():
    """Test non-palindrome with spaces."""
    assert is_palindrome("hello world") is False


def test_palindrome_with_multiple_spaces():
    """Test palindrome with multiple consecutive spaces."""
    assert is_palindrome("race   car") is True


def test_two_character_palindrome():
    """Test two-character palindrome."""
    assert is_palindrome("aa") is True


def test_two_character_not_palindrome():
    """Test two-character non-palindrome."""
    assert is_palindrome("ab") is False


def test_complex_palindrome():
    """Test complex palindrome with various characters."""
    assert is_palindrome("Was it a car or a cat I saw") is True


def test_numeric_palindrome():
    """Test palindrome with numbers."""
    assert is_palindrome("12321") is True


def test_mixed_alphanumeric_palindrome():
    """Test palindrome with mixed letters and numbers."""
    assert is_palindrome("a1b2b1a") is True


def test_palindrome_all_same_character():
    """Test palindrome with all same characters."""
    assert is_palindrome("aaaa") is True


def test_palindrome_with_leading_trailing_spaces():
    """Test palindrome with leading and trailing spaces."""
    assert is_palindrome("  racecar  ") is True


def test_main_with_exit_command():
    """Test main function exits properly with 'exit' command."""
    with patch('builtins.input', return_value='exit'):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Exiting program..." in output


def test_main_with_palindrome_input():
    """Test main function with palindrome input."""
    inputs = ['racecar', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "is a palindrome" in output


def test_main_with_non_palindrome_input():
    """Test main function with non-palindrome input."""
    inputs = ['hello', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "is NOT a palindrome" in output


def test_main_with_empty_input():
    """Test main function handles empty input."""
    inputs = ['', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Please enter a non-empty string" in output


def test_main_displays_title():
    """Test that main function displays title."""
    with patch('builtins.input', return_value='exit'):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Palindrome Checker" in output
