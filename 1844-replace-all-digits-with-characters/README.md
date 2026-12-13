# 1954. Replace All Digits with Characters

## Problem

You are given a string `s` containing lowercase English letters at even indices and digits at odd indices.

For every digit, we need to replace it with a character obtained by shifting the previous character forward by the value of that digit.

The shifting operation is:

```python
shift(c, x) = chr(ord(c) + x)
```

For example:
- `shift('a', 1) = 'b'`
- `shift('a', 5) = 'f'`
- `shift('x', 0) = 'x'`

We need to replace every digit and return the modified string.

## Examples

**Example 1:**

```python
Input: s = "a1c1e1"
Output: "abcdef"
```

Explanation:
- `a + 1 = b`
- `c + 1 = d`
- `e + 1 = f`

**Example 2:**

```python
Input: s = "a1b2c3d4e"
Output: "abbdcfdhe"
```

Explanation:
- `a + 1 = b`
- `b + 2 = d`
- `c + 3 = f`
- `d + 4 = h`

The final character `e` remains unchanged because it is a letter, not a digit.

## Approach: String Traversal + ASCII Manipulation

We traverse the string character by character.

For every character:
- If it is a digit, convert the previous character into its ASCII value, add the digit, and convert the result back into a character.
- If it is not a digit, simply add it to the result.

We use three Python functions:

### 1. `isdigit()`

```python
s[i].isdigit()
```

Checks whether the current character is a digit.

For example:

```python
'a'.isdigit()  # False
'5'.isdigit()  # True
```

### 2. `ord()`

```python
ord('a')
```

Converts a character into its Unicode code point.

For lowercase English letters, the values are consecutive:

| Character | ASCII value |
|---|---:|
| a | 97 |
| b | 98 |
| c | 99 |
| d | 100 |
| e | 101 |

For example:

```python
ord('a') = 97
```

### 3. `chr()`

```python
chr(98)
```

Converts a Unicode code point back into a character.

For example:

```python
chr(98) = 'b'
```

Combining `ord()` and `chr()` allows us to shift characters easily.

For example:

```python
chr(ord('a') + 2)
```

Calculation:

```python
chr(97 + 2)
chr(99)
'c'
```

Therefore, shifting `'a'` by `2` gives `'c'`.

## Code

```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        res = []

        for i in range(len(s)):
            if s[i].isdigit():
                res.append(chr(ord(s[i - 1]) + int(s[i])))
            else:
                res.append(s[i])

        return ''.join(res)
```

## Code Explanation

### 1. Initialize the result list

```python
res = []
```

We create an empty list to store the modified characters.

We use a list because strings in Python are immutable. Instead of modifying the original string, we build the result character by character.

### 2. Traverse the string

```python
for i in range(len(s)):
```

We iterate through every index of the string.

### 3. Check whether the character is a digit

```python
if s[i].isdigit():
```

If the current character is a digit, we need to replace it.

### 4. Shift the previous character

```python
res.append(chr(ord(s[i - 1]) + int(s[i])))
```

This is the main logic.

Let's break it down:

- `s[i - 1]` gets the character immediately before the current digit.
- `ord(s[i - 1])` converts that character into its Unicode code point.
- `int(s[i])` converts the digit from a string into an integer.
- We add the digit to the character's code point.
- `chr()` converts the resulting value back into a character.
- `append()` adds the new character to the result list.

For example, if:

```python
s[i - 1] = 'a'
s[i] = '2'
```

Then:

```python
chr(ord('a') + int('2'))
chr(97 + 2)
chr(99)
'c'
```

So `'2'` gets replaced with `'c'`.

### 5. Keep letters unchanged

```python
else:
    res.append(s[i])
```

If the current character is not a digit, we simply add it to the result list without changing it.

### 6. Convert the list into a string

```python
return ''.join(res)
```

Finally, we use `join()` to combine all characters in the result list into a single string.

## Dry Run

Consider:

```python
s = "a1c1e1"
```

Initially:

```python
res = []
```

We traverse the string character by character.

| Index (`i`) | `s[i]` | Operation | Character added | `res` |
|---:|---|---|---|---|
| 0 | `a` | Letter, unchanged | `a` | `['a']` |
| 1 | `1` | Shift `a` by 1 | `b` | `['a', 'b']` |
| 2 | `c` | Letter, unchanged | `c` | `['a', 'b', 'c']` |
| 3 | `1` | Shift `c` by 1 | `d` | `['a', 'b', 'c', 'd']` |
| 4 | `e` | Letter, unchanged | `e` | `['a', 'b', 'c', 'd', 'e']` |
| 5 | `1` | Shift `e` by 1 | `f` | `['a', 'b', 'c', 'd', 'e', 'f']` |

After the loop:

```python
res = ['a', 'b', 'c', 'd', 'e', 'f']
```

We combine the list:

```python
''.join(res)
```

**Final Output:**

```python
"abcdef"
```

## Why Does It Work?

The problem guarantees that every digit appears at an odd index and the character immediately before it is a lowercase English letter.

The Unicode code points of lowercase English letters are consecutive.

Therefore, adding the digit's integer value to the previous character's code point gives exactly the shifted character.

Our algorithm:
1. Preserves every existing letter.
2. Replaces every digit with the correctly shifted previous character.
3. Combines all resulting characters in their original order.

Since every character is processed exactly once, all digits are replaced correctly.

## Algorithm

1. Create an empty list `res`.
2. Traverse the string using a loop.
3. For every character:
   - If it is a digit:
     - Get the previous character.
     - Convert it using `ord()`.
     - Convert the digit into an integer.
     - Add the digit to the character's code point.
     - Convert the result back using `chr()`.
     - Append the shifted character.
   - Otherwise, append the original character.
4. Join the result list into a string.
5. Return the modified string.

## Complexity Analysis

Let `n` be the length of the input string.

**Time Complexity: O(n)**

- We traverse the string exactly once.
- Each character requires constant-time operations.
- Joining the result list takes O(n).

Therefore, the overall time complexity is **O(n)**.

**Space Complexity: O(n)**

We create a result list containing all `n` characters of the modified string.

Therefore, the auxiliary space complexity is **O(n)**.

## Concepts Used

- String Traversal
- ASCII / Unicode Character Manipulation
- Type Conversion
- List Operations
- String Building

## Python Features Used

- `isdigit()` to check whether a character is a digit.
- `ord()` to convert a character into its Unicode code point.
- `chr()` to convert a code point back into a character.
- `int()` to convert a digit character into an integer.
- `append()` to add characters to a list.
- `join()` to combine a list of characters into a string.

## Key Takeaways

- `ord()` converts a character into its Unicode code point.
- `chr()` converts a code point back into a character.
- Adding an integer to a character's code point shifts it forward.
- `isdigit()` helps distinguish digits from letters.
- Building a string using a list and `join()` is an efficient approach.
- A single traversal is sufficient to solve this problem.

## Author

**Ramit Sarker**
