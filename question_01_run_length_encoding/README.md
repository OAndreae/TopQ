# Question 1: Run-Length Encoding

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Problem Statement

Suppose we are given a string `"aaabbbbbccccdaa"`, then we need to print `"a3b5c4d1a2"`.

This is a classic **run-length encoding** problem where consecutive identical characters are compressed into the format: `character + count`.

## Quick Start

### Running the Solution

```bash
# Run the main solution
python solution.py

# Run tests
python test_solution.py

# Run with verbose test output
python -m pytest test_solution.py -v
```

### Using the Function

```python
from solution import run_length_encode

# Basic usage
result = run_length_encode("aaabbbbbccccdaa")
print(result)  # Output: "a3b5c4d1a2"

# More examples
print(run_length_encode("aabbcc"))    # Output: "a2b2c2"
print(run_length_encode("abc"))       # Output: "a1b1c1"
print(run_length_encode("aaaaa"))     # Output: "a5"
```

## Files in This Directory

```
question_01_run_length_encoding/
├── README.md           # This file - quick start and overview
├── EXPLANATION.md      # Detailed explanation and tutorial
├── solution.py         # Python implementation with documentation
└── test_solution.py    # Comprehensive test suite
```

## Solution Overview

### Algorithm

- **Approach**: Single pass through the string with character tracking
- **Time Complexity**: O(n) where n is the length of the input string
- **Space Complexity**: O(n) for the result string

### Key Features

✅ **Efficient**: Single pass algorithm
✅ **Well-documented**: Comprehensive docstrings and comments
✅ **Type-safe**: Full type hints
✅ **Robust**: Input validation and error handling
✅ **Tested**: 20+ test cases covering edge cases
✅ **Pythonic**: Follows PEP 8 and Python best practices

## Example Walkthrough

```
Input: "aaabbbbbccccdaa"

Processing:
  "aaa"     → "a3"
  "bbbbb"   → "b5"
  "cccc"    → "c4"
  "d"       → "d1"
  "aa"      → "a2"

Output: "a3b5c4d1a2"
```

## Learning Resources

### For Beginners

1. **Start here**: Read [`EXPLANATION.md`](./EXPLANATION.md) for a complete tutorial
2. **Then**: Review the code in [`solution.py`](./solution.py)
3. **Finally**: Run the tests to see edge cases

### For Interview Prep

- **Time to solve**: 15-20 minutes
- **Difficulty**: Easy to Medium
- **Topics**: String manipulation, array traversal, counting
- **Companies**: Goldman Sachs, and many others

### Key Concepts

- Run-length encoding
- Single pass algorithms
- Edge case handling (empty strings, single characters, etc.)
- String building efficiency in Python (list + join vs concatenation)

## Common Mistakes to Avoid

1. ❌ Using a HashMap to count characters (loses order and consecutive grouping)
2. ❌ Forgetting to append the last character group
3. ❌ Using string concatenation in a loop (inefficient)
4. ❌ Not handling edge cases (empty string, single character)

## Testing

The test suite includes:

- ✅ Basic examples from problem statement
- ✅ Edge cases (empty, single character, all same, no repeats)
- ✅ Special characters and whitespace
- ✅ Case sensitivity
- ✅ Performance tests with large inputs
- ✅ Error handling for invalid inputs

Run tests:
```bash
python test_solution.py
```

Expected output:
```
test_all_same_character ... ok
test_alternating_characters ... ok
test_basic_example ... ok
test_case_sensitivity ... ok
test_empty_string ... ok
...
Ran 17 tests in 0.005s

OK
```

## Requirements

- Python 3.7 or higher
- No external dependencies required for the solution
- `pytest` (optional, for advanced test running)

## Installation

No installation required! Just clone and run:

```bash
cd question_01_run_length_encoding
python solution.py
```

## Related Problems

- **String Decompression**: Decode run-length encoded strings
- **LeetCode 443**: String Compression (in-place variant)
- **LeetCode 38**: Count and Say
- **LeetCode 271**: Encode and Decode Strings

## Contributing

Feel free to:
- Add more test cases
- Optimize the solution
- Improve documentation
- Add alternative implementations

## License

MIT License - feel free to use this for learning and teaching.

## Author

Solution for Goldman Sachs Interview Question Collection

---

**Need help?** Check [`EXPLANATION.md`](./EXPLANATION.md) for a detailed step-by-step tutorial!
