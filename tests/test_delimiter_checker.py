"""
Tests for delimiter_checker module.
"""

import sys
import os
from io import StringIO
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from utils.delimiter_checker import is_symmetric, main


def test_symmetric_parentheses():
    """Test symmetric parentheses."""
    is_sym, message = is_symmetric("()")
    assert is_sym is True
    assert message == "Symmetric"


def test_symmetric_multiple_types():
    """Test symmetric delimiters of multiple types."""
    is_sym, message = is_symmetric("(){}[]")
    assert is_sym is True
    assert message == "Symmetric"


def test_symmetric_nested():
    """Test symmetric nested delimiters."""
    is_sym, message = is_symmetric("({[]})")
    assert is_sym is True
    assert message == "Symmetric"


def test_symmetric_with_content():
    """Test symmetric delimiters with content inside."""
    is_sym, message = is_symmetric("( ){[ 1 ]( 1 + 3 )( ){ }}")
    assert is_sym is True
    assert message == "Symmetric"


def test_asymmetric_unclosed():
    """Test asymmetric delimiters (unclosed)."""
    is_sym, message = is_symmetric("( ( ( )")
    assert is_sym is False
    assert message == "Asymmetric"


def test_asymmetric_mismatched():
    """Test asymmetric delimiters (mismatched types)."""
    is_sym, message = is_symmetric("( 11 }")
    assert is_sym is False
    assert message == "Asymmetric"


def test_asymmetric_unopened():
    """Test asymmetric delimiters (closing without opening)."""
    is_sym, message = is_symmetric("( 23 ( 2 - 3);")
    assert is_sym is False
    assert message == "Asymmetric"


def test_empty_string():
    """Test empty string is symmetric."""
    is_sym, message = is_symmetric("")
    assert is_sym is True
    assert message == "Symmetric"


def test_no_delimiters():
    """Test string with no delimiters is symmetric."""
    is_sym, message = is_symmetric("hello world 123")
    assert is_sym is True
    assert message == "Symmetric"


def test_single_opening():
    """Test single opening delimiter is asymmetric."""
    is_sym, message = is_symmetric("(")
    assert is_sym is False
    assert message == "Asymmetric"


def test_single_closing():
    """Test single closing delimiter is asymmetric."""
    is_sym, message = is_symmetric(")")
    assert is_sym is False
    assert message == "Asymmetric"


def test_wrong_order():
    """Test delimiters in wrong order."""
    is_sym, message = is_symmetric("([)]")
    assert is_sym is False
    assert message == "Asymmetric"


def test_complex_symmetric():
    """Test complex symmetric expression."""
    is_sym, message = is_symmetric("{[()()]}")
    assert is_sym is True
    assert message == "Symmetric"


def test_complex_asymmetric():
    """Test complex asymmetric expression."""
    is_sym, message = is_symmetric("{[(])}")
    assert is_sym is False
    assert message == "Asymmetric"


def test_multiple_unclosed():
    """Test multiple unclosed delimiters."""
    is_sym, message = is_symmetric("((({")
    assert is_sym is False
    assert message == "Asymmetric"


def test_only_opening_delimiters():
    """Test string with only opening delimiters."""
    is_sym, message = is_symmetric("([{")
    assert is_sym is False
    assert message == "Asymmetric"


def test_only_closing_delimiters():
    """Test string with only closing delimiters."""
    is_sym, message = is_symmetric(")]}")
    assert is_sym is False
    assert message == "Asymmetric"


def test_symmetric_with_alphanumeric():
    """Test symmetric delimiters mixed with alphanumeric content."""
    is_sym, message = is_symmetric("a(b[c{d}e]f)g")
    assert is_sym is True
    assert message == "Symmetric"


def test_main_with_exit_command():
    """Test main function exits properly with 'exit' command."""
    with patch('builtins.input', return_value='exit'):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Exiting program..." in output


def test_main_with_valid_input():
    """Test main function with valid symmetric input."""
    inputs = ['()', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Symmetric" in output


def test_main_with_invalid_input():
    """Test main function with invalid asymmetric input."""
    inputs = ['((', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Asymmetric" in output


def test_main_with_empty_input():
    """Test main function handles empty input."""
    inputs = ['', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Please enter a non-empty string" in output


def test_main_displays_example_test_cases():
    """Test that main function displays example test cases."""
    with patch('builtins.input', return_value='exit'):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Example test cases:" in output
            assert "( ){[ 1 ]( 1 + 3 )( ){ }}" in output
