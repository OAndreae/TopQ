"""
Run-Length Encoding Solution

Problem Statement:
Given a string with consecutive repeating characters, encode it by replacing
each sequence of identical characters with the character followed by its count.

Example:
    Input:  "aaabbbbbccccdaa"
    Output: "a3b5c4d1a2"

Author: Solution for Goldman Sachs Interview Question #1
"""

from typing import Optional


def run_length_encode(input_string: str) -> str:
    """
    Encode a string using run-length encoding.

    This function compresses consecutive repeated characters into the format
    'character + count'. Each group of consecutive identical characters is
    replaced with the character followed by the number of times it appears.

    Time Complexity: O(n) where n is the length of the input string
    Space Complexity: O(n) for the result string in worst case (no compression)

    Args:
        input_string (str): The string to encode. Can contain any characters.

    Returns:
        str: The run-length encoded string.

    Examples:
        >>> run_length_encode("aaabbbbbccccdaa")
        'a3b5c4d1a2'

        >>> run_length_encode("aabbcc")
        'a2b2c2'

        >>> run_length_encode("a")
        'a1'

        >>> run_length_encode("")
        ''

        >>> run_length_encode("abc")
        'a1b1c1'

    Raises:
        TypeError: If input_string is not a string.
    """
    # Input validation
    if not isinstance(input_string, str):
        raise TypeError(f"Expected string, got {type(input_string).__name__}")

    # Handle empty string edge case
    if not input_string:
        return ""

    # Initialize result list (more efficient than string concatenation)
    result = []

    # Track the current character and its count
    current_char = input_string[0]
    count = 1

    # Iterate through the string starting from the second character
    for i in range(1, len(input_string)):
        if input_string[i] == current_char:
            # Same character, increment count
            count += 1
        else:
            # Different character, append the previous character and count
            result.append(f"{current_char}{count}")

            # Reset for the new character
            current_char = input_string[i]
            count = 1

    # Don't forget to append the last character and its count
    result.append(f"{current_char}{count}")

    return "".join(result)


def run_length_encode_optimized(input_string: str) -> str:
    """
    Alternative implementation using enumerate for cleaner iteration.

    This is a more Pythonic approach that achieves the same result.

    Time Complexity: O(n)
    Space Complexity: O(n)

    Args:
        input_string (str): The string to encode.

    Returns:
        str: The run-length encoded string.
    """
    if not isinstance(input_string, str):
        raise TypeError(f"Expected string, got {type(input_string).__name__}")

    if not input_string:
        return ""

    result = []
    current_char = input_string[0]
    count = 1

    for char in input_string[1:]:
        if char == current_char:
            count += 1
        else:
            result.append(f"{current_char}{count}")
            current_char = char
            count = 1

    result.append(f"{current_char}{count}")
    return "".join(result)


def main():
    """
    Demonstration of the run-length encoding function with various examples.
    """
    test_cases = [
        "aaabbbbbccccdaa",
        "aabbcc",
        "a",
        "abc",
        "",
        "aaaabbbbbbcccddddd",
    ]

    print("Run-Length Encoding Demonstration")
    print("=" * 60)

    for test in test_cases:
        try:
            result = run_length_encode(test)
            print(f"Input:  '{test}'")
            print(f"Output: '{result}'")
            print("-" * 60)
        except Exception as e:
            print(f"Error processing '{test}': {e}")
            print("-" * 60)


if __name__ == "__main__":
    main()
