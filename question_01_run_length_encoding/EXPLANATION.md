# Run-Length Encoding: Complete Explanation

## Problem Statement

Given a string with consecutive repeating characters, encode it by replacing each sequence of identical characters with the character followed by its count.

**Example:**
- Input: `"aaabbbbbccccdaa"`
- Output: `"a3b5c4d1a2"`

## Understanding the Problem

### What is Run-Length Encoding?

Run-Length Encoding (RLE) is a simple form of data compression where sequences of the same data value (runs) are stored as a single value and count, rather than as the original sequence.

### Visual Breakdown

Let's trace through the example step by step:

```
Input: "aaabbbbbccccdaa"

Step 1: a a a → a3
Step 2: b b b b b → b5
Step 3: c c c c → c4
Step 4: d → d1
Step 5: a a → a2

Output: "a3b5c4d1a2"
```

### Key Observations

1. **Order matters**: Characters must be processed sequentially to maintain the original sequence
2. **Consecutive only**: Only consecutive identical characters are grouped together
   - `"aabaa"` → `"a2b1a2"` (not `"a4b1"`)
3. **Count includes singles**: Even single characters get a count
   - `"d"` → `"d1"`

## Algorithm Explanation

### Approach: Single Pass with Counter

We can solve this problem efficiently in a single pass through the string:

1. **Initialize tracking variables**:
   - `current_char`: The character we're currently counting
   - `count`: How many times we've seen this character consecutively
   - `result`: List to build our encoded string

2. **Iterate through the string**:
   - If the current character matches `current_char`, increment `count`
   - If different, append `current_char + count` to result, then reset

3. **Handle the last group**: Don't forget to append the final character group

### Pseudocode

```
function run_length_encode(input_string):
    if input_string is empty:
        return ""

    result = []
    current_char = first character of input_string
    count = 1

    for each character from second to last:
        if character == current_char:
            count = count + 1
        else:
            append (current_char + count) to result
            current_char = character
            count = 1

    append (current_char + count) to result
    return join(result)
```

### Step-by-Step Example

Let's trace `"aaabbbbbccccdaa"`:

| Index | Character | current_char | count | Action | Result so far |
|-------|-----------|--------------|-------|--------|---------------|
| 0     | a         | a            | 1     | Initialize | [] |
| 1     | a         | a            | 2     | Same char, count++ | [] |
| 2     | a         | a            | 3     | Same char, count++ | [] |
| 3     | b         | b            | 1     | Different! Append "a3" | ["a3"] |
| 4     | b         | b            | 2     | Same char, count++ | ["a3"] |
| 5     | b         | b            | 3     | Same char, count++ | ["a3"] |
| 6     | b         | b            | 4     | Same char, count++ | ["a3"] |
| 7     | b         | b            | 5     | Same char, count++ | ["a3"] |
| 8     | c         | c            | 1     | Different! Append "b5" | ["a3", "b5"] |
| 9     | c         | c            | 2     | Same char, count++ | ["a3", "b5"] |
| 10    | c         | c            | 3     | Same char, count++ | ["a3", "b5"] |
| 11    | c         | c            | 4     | Same char, count++ | ["a3", "b5"] |
| 12    | d         | d            | 1     | Different! Append "c4" | ["a3", "b5", "c4"] |
| 13    | a         | a            | 1     | Different! Append "d1" | ["a3", "b5", "c4", "d1"] |
| 14    | a         | a            | 2     | Same char, count++ | ["a3", "b5", "c4", "d1"] |
| END   | -         | a            | 2     | Append final "a2" | ["a3", "b5", "c4", "d1", "a2"] |

**Final Result:** `"a3b5c4d1a2"`

## Complexity Analysis

### Time Complexity: O(n)

- We iterate through the string exactly once
- Each character is processed in constant time
- String joining at the end is O(n) where n is the result length
- **Overall: O(n)** where n is the length of input string

### Space Complexity: O(n)

- In the worst case (no consecutive characters), the result is 2n characters long
- Example: `"abc"` → `"a1b1c1"` (3 chars → 6 chars)
- **Overall: O(n)** for the result storage

## Edge Cases

### 1. Empty String
```python
Input:  ""
Output: ""
```

### 2. Single Character
```python
Input:  "a"
Output: "a1"
```

### 3. No Consecutive Repeats
```python
Input:  "abcdef"
Output: "a1b1c1d1e1f1"
# Worst case for compression - actually expands!
```

### 4. All Same Character
```python
Input:  "aaaaa"
Output: "a5"
# Best case for compression
```

### 5. Case Sensitivity
```python
Input:  "AAAaaa"
Output: "A3a3"
# 'A' and 'a' are different characters
```

### 6. Special Characters
```python
Input:  "!!!???"
Output: "!3?3"
```

## Common Pitfalls and How to Avoid Them

### Pitfall 1: Using HashMap (Wrong!)

**Incorrect Approach:**
```python
# DON'T DO THIS
def wrong_solution(s):
    count_map = {}
    for char in s:
        count_map[char] = count_map.get(char, 0) + 1

    result = ""
    for char, count in count_map.items():
        result += char + str(count)
    return result
```

**Why it's wrong:**
- This counts ALL occurrences of each character, not consecutive runs
- `"aabaa"` would incorrectly give `"a4b1"` instead of `"a2b1a2"`
- HashMap doesn't preserve order (in Python 3.6+, it does, but still wrong logic)

### Pitfall 2: Forgetting the Last Group

**Incorrect:**
```python
# This forgets to append the last character group!
for i in range(1, len(s)):
    if s[i] != current_char:
        result.append(f"{current_char}{count}")
        current_char = s[i]
        count = 1
# Missing: result.append(f"{current_char}{count}")
```

### Pitfall 3: String Concatenation in Loop (Inefficient)

**Inefficient:**
```python
result = ""
for ...:
    result += char + str(count)  # Creates new string each time!
```

**Better:**
```python
result = []
for ...:
    result.append(f"{char}{count}")  # Append to list
return "".join(result)  # Join once at end
```

## Python Best Practices Demonstrated

1. **Type Hints**: Clear function signatures with type annotations
2. **Docstrings**: Comprehensive documentation with examples
3. **Input Validation**: Check for correct input types
4. **List Building**: Use list append + join instead of string concatenation
5. **Edge Case Handling**: Explicit handling of empty strings
6. **Meaningful Names**: `current_char`, `count`, `result` are self-documenting
7. **Comments**: Explain the "why" not the "what"
8. **Testing**: Comprehensive test suite with edge cases

## Interview Tips

### How to Approach This in an Interview

1. **Clarify Requirements**:
   - "Should I include count even for single characters?" (Yes)
   - "Are uppercase and lowercase different?" (Yes)
   - "What about empty string?" (Return empty)

2. **Discuss Examples**:
   - Walk through the given example
   - Propose edge cases: empty, single char, no repeats

3. **Explain Your Approach**:
   - "I'll use a single pass through the string"
   - "Track current character and its count"
   - "When character changes, append to result"

4. **Code Incrementally**:
   - Start with the basic case
   - Add edge case handling
   - Add input validation

5. **Test Your Code**:
   - Walk through your example
   - Test edge cases
   - Check for off-by-one errors

### Time Management

- **5 min**: Understand problem, clarify, discuss approach
- **10 min**: Write the solution
- **5 min**: Test with examples and edge cases
- **Total: 20 minutes** for a complete solution

## Related Problems

1. **String Decompression**: Reverse of this problem (decode `"a3b2"` → `"aaabb"`)
2. **String Compression (LeetCode 443)**: Similar but with in-place modification
3. **Count and Say (LeetCode 38)**: Uses run-length encoding iteratively
4. **Encode and Decode Strings (LeetCode 271)**: More complex encoding

## Further Reading

- [Run-Length Encoding on Wikipedia](https://en.wikipedia.org/wiki/Run-length_encoding)
- [String Compression Techniques](https://www.geeksforgeeks.org/run-length-encoding/)
- [Python String Performance](https://docs.python.org/3/faq/programming.html#what-is-the-most-efficient-way-to-concatenate-many-strings-together)
