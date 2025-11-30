"""
Tests for request_processor module.
"""

import sys
import os
from io import StringIO
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from utils.request_processor import RequestProcessor, main


def test_generate_request_creates_valid_request():
    """Test that generate_request creates a request with proper structure."""
    processor = RequestProcessor()
    request = processor.generate_request()
    
    assert 'id' in request
    assert 'status' in request
    assert request['status'] == 'pending'
    assert isinstance(request['id'], str)
    assert len(request['id']) > 0


def test_generate_request_adds_to_queue():
    """Test that generate_request adds request to queue."""
    processor = RequestProcessor()
    initial_size = processor.get_queue_size()
    
    processor.generate_request()
    
    assert processor.get_queue_size() == initial_size + 1


def test_process_request_removes_from_queue():
    """Test that process_request removes request from queue."""
    processor = RequestProcessor()
    processor.generate_request()
    initial_size = processor.get_queue_size()
    
    processor.process_request()
    
    assert processor.get_queue_size() == initial_size - 1


def test_process_request_changes_status():
    """Test that process_request changes request status to processed."""
    processor = RequestProcessor()
    processor.generate_request()
    
    processed_request = processor.process_request()
    
    assert processed_request['status'] == 'processed'


def test_process_request_on_empty_queue():
    """Test that process_request returns None when queue is empty."""
    processor = RequestProcessor()
    
    result = processor.process_request()
    
    assert result is None


def test_process_request_fifo_order():
    """Test that requests are processed in FIFO order."""
    processor = RequestProcessor()
    
    request1 = processor.generate_request()
    request2 = processor.generate_request()
    request3 = processor.generate_request()
    
    processed1 = processor.process_request()
    processed2 = processor.process_request()
    processed3 = processor.process_request()
    
    assert processed1['id'] == request1['id']
    assert processed2['id'] == request2['id']
    assert processed3['id'] == request3['id']


def test_get_queue_size_initially_zero():
    """Test that queue size is initially zero."""
    processor = RequestProcessor()
    
    assert processor.get_queue_size() == 0


def test_get_queue_size_after_operations():
    """Test queue size after multiple operations."""
    processor = RequestProcessor()
    
    processor.generate_request()
    processor.generate_request()
    assert processor.get_queue_size() == 2
    
    processor.process_request()
    assert processor.get_queue_size() == 1
    
    processor.generate_request()
    assert processor.get_queue_size() == 2
    
    processor.process_request()
    processor.process_request()
    assert processor.get_queue_size() == 0


def test_multiple_processors_independent():
    """Test that multiple processors maintain independent queues."""
    processor1 = RequestProcessor()
    processor2 = RequestProcessor()
    
    processor1.generate_request()
    processor1.generate_request()
    
    processor2.generate_request()
    
    assert processor1.get_queue_size() == 2
    assert processor2.get_queue_size() == 1


def test_main_with_exit_command():
    """Test main function exits properly with 'exit' command."""
    with patch('builtins.input', return_value='exit'):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Exiting program..." in output


def test_main_with_generate_command():
    """Test main function with 'generate' command."""
    inputs = ['generate', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Request" in output
            assert "generated and added to queue" in output
            assert "Queue size:" in output


def test_main_with_process_command():
    """Test main function with 'process' command."""
    inputs = ['generate', 'process', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "processed" in output


def test_main_with_process_empty_queue():
    """Test main function processes from empty queue."""
    inputs = ['process', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Queue is empty" in output


def test_main_with_unknown_command():
    """Test main function handles unknown command."""
    inputs = ['invalid', 'exit']
    with patch('builtins.input', side_effect=inputs):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Unknown command" in output


def test_main_displays_title_and_commands():
    """Test that main function displays title and available commands."""
    with patch('builtins.input', return_value='exit'):
        with patch('sys.stdout', new=StringIO()) as fake_output:
            main()
            output = fake_output.getvalue()
            assert "Request Processing System" in output
            assert "Commands:" in output
