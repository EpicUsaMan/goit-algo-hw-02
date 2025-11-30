# Algorithms Homework - Queue and Deque Applications

![Coverage](coverage.svg)

This project contains three Python programs demonstrating the practical use of queue and deque data structures.

## Python Version
Python 3.8 or higher required

## Project Structure

```
goit-algo-hw-02/
├── src/
│   └── utils/
│       ├── request_processor.py      # Task 1: Request queue processing
│       ├── palindrome_checker.py     # Task 2: Palindrome checker
│       └── delimiter_checker.py      # Task 3: Delimiter symmetry checker
├── tests/
│   ├── test_request_processor.py
│   ├── test_palindrome_checker.py
│   └── test_delimiter_checker.py
└── README.md
```

## Utilities

### 1. request_processor

Simulates a service center request processing system using Queue from the `queue` module.

**Description:**  
This utility implements a FIFO (First-In-First-Out) queue system that generates requests with unique IDs, adds them to a queue, and processes them sequentially. It demonstrates real-world queue operations like those used in service centers, print spoolers, or task schedulers.

**Main Components:**
- `RequestProcessor` - Class managing the request queue
- `generate_request()` - Creates a new request with unique ID and adds it to the queue
- `process_request()` - Removes and processes the oldest request from the queue
- `get_queue_size()` - Returns the current number of requests in the queue

**Usage:**
```bash
python src/utils/request_processor.py
```

Commands:
- `generate` - Create and queue a new request
- `process` - Process the oldest request
- `exit` - Quit the program

### 2. palindrome_checker

Checks if a string is a palindrome using deque from the `collections` module.

**Description:**  
This utility uses a double-ended queue (deque) to efficiently check if a string reads the same forwards and backwards. It's case-insensitive and ignores spaces, making it suitable for checking real-world phrases.

**Main Functions:**
- `is_palindrome(input_string: str) -> bool` - Checks if a string is a palindrome by comparing characters from both ends using deque operations

**Features:**
- Case-insensitive comparison
- Ignores spaces
- Handles strings with even and odd lengths
- Efficient O(n) time complexity

**Usage:**
```bash
python src/utils/palindrome_checker.py
```

**Examples:**
- "racecar" → True
- "A man a plan a canal Panama" → True
- "hello" → False

### 3. delimiter_checker

Validates delimiter symmetry in expressions using a stack data structure.

**Description:**  
This utility checks if delimiters (parentheses, brackets, braces) in a string are properly balanced and paired. It uses a stack to track opening delimiters and ensures each closing delimiter matches the most recent opening delimiter.

**Main Functions:**
- `is_symmetric(input_string: str) -> tuple[bool, str]` - Checks if delimiters are properly balanced and returns a tuple with the result and message

**Supported Delimiters:**
- Parentheses: `( )`
- Brackets: `[ ]`
- Braces: `{ }`

**Usage:**
```bash
python src/utils/delimiter_checker.py
```

**Examples:**
- `( ){[ 1 ]( 1 + 3 )( ){ }}` → Symmetric
- `( 23 ( 2 - 3);` → Asymmetric
- `( 11 }` → Asymmetric

## Running Tests

This project uses `pytest` for testing. Make sure pytest is installed:

```bash
pip install pytest
```

### Run all tests:
```bash
pytest tests/
```

### Run tests with verbose output:
```bash
pytest tests/ -v
```

### Run specific test file:
```bash
pytest tests/test_request_processor.py
pytest tests/test_palindrome_checker.py
pytest tests/test_delimiter_checker.py
```

### Run tests with coverage:
```bash
pip install pytest-cov
pytest tests/ --cov=src/utils --cov-report=term-missing
```

## Test Coverage

All utilities have comprehensive test coverage including:
- **Normal behavior tests** - Testing expected functionality
- **Edge case tests** - Testing boundary conditions (empty inputs, single elements, etc.)
- **Error handling tests** - Testing error scenarios

### Request Processor Tests
- Request generation and queueing
- Request processing and status changes
- FIFO order verification
- Empty queue handling
- Multiple independent processors

### Palindrome Checker Tests
- Simple palindromes (odd and even length)
- Case-insensitive checking
- Space handling
- Edge cases (empty string, single character)
- Complex phrases

### Delimiter Checker Tests
- Symmetric delimiter patterns
- Nested delimiters
- Mismatched delimiters
- Unclosed delimiters
- Mixed content with delimiters

## Installation

Clone the repository:
```bash
git clone https://github.com/yourusername/goit-algo-hw-02.git
cd goit-algo-hw-02
```

No additional dependencies required beyond Python standard library for running the utilities.

For testing, install pytest:
```bash
pip install pytest
```

## Implementation Details

### Task 1: Request Processor
- Uses `queue.Queue` for thread-safe FIFO operations
- Generates unique request IDs using `uuid`
- Maintains request status (pending/processed)
- Interactive command-line interface

### Task 2: Palindrome Checker
- Uses `collections.deque` for efficient pop operations from both ends
- O(n) time complexity where n is string length
- O(n) space complexity for the deque
- Normalizes input by removing spaces and converting to lowercase

### Task 3: Delimiter Checker
- Uses Python list as a stack (with append/pop operations)
- O(n) time complexity where n is string length
- O(n) worst-case space complexity when all delimiters are opening
- Returns both boolean result and descriptive message

## License

This project is created for educational purposes as part of GoIT algorithm homework.
