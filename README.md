# Python Calculator

A simple Python calculator project that performs basic arithmetic operations. This project includes the implementation of the calculator functions and a suite of unit tests to verify their correctness.

## Features

The calculator supports the following operations:

- **Addition (`sum`)**: Adds two numbers.
- **Subtraction (`sub`)**: Subtracts the second number from the first.
- **Multiplication (`mul`)**: Multiplies two numbers.
- **Division (`div`)**: Divides the first number by the second.

## How to Use

You can import the functions from `calculator.py` to use them in your own scripts:

```python
from calculator import sum, sub, mul, div

# Example usage
print(sum(10, 5))  # Output: 15
print(sub(10, 5))  # Output: 5
print(mul(10, 5))  # Output: 50
print(div(10, 5))  # Output: 2.0
```

## Running Tests

This project comes with a test suite using Python's built-in `unittest` framework. To run the tests and verify that the calculator is working correctly, run the following command in your terminal:

```bash
python calculator_test_cases.py
```

If all tests pass, you will see an output similar to:

```text
....
----------------------------------------------------------------------
Ran 4 tests in xs

OK
```

## File Structure

- **`calculator.py`**: The main module containing the arithmetic functions.
- **`calculator_test_cases.py`**: The test file containing unit tests for each function.
- **`README.md`**: Project documentation.
