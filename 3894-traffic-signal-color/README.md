# 3894. Traffic Signal Color

## Problem

You are given an integer `timer` representing the remaining time in seconds on a traffic signal.

The traffic signal follows these rules:

| Timer Condition | Signal |
|---|---|
| `timer == 0` | `"Green"` |
| `timer == 30` | `"Orange"` |
| `30 < timer <= 90` | `"Red"` |
| Any other value | `"Invalid"` |

We need to check the value of `timer` and return the corresponding signal color.

## Examples

**Example 1:**

```python
Input: timer = 60
Output: "Red"
```

Explanation:

Since `60` is greater than `30` and less than or equal to `90`, the signal is `"Red"`.

**Example 2:**

```python
Input: timer = 5
Output: "Invalid"
```

Explanation:

`5` does not satisfy any of the given conditions, so we return `"Invalid"`.

## Approach: Conditional Statements (if-elif-else)

This problem can be solved using simple conditional statements.

We check each condition one by one.

### 1. Check for Green

```python
if timer == 0:
    return 'Green'
```

If the timer is exactly `0`, return `"Green"`.

### 2. Check for Orange

```python
elif timer == 30:
    return 'Orange'
```

If the timer is exactly `30`, return `"Orange"`.

We use `elif` because this condition should only be checked if the previous condition is false.

### 3. Check for Red

```python
elif timer > 30 and timer <= 90:
    return 'Red'
```

Here, two conditions must be true:

- `timer > 30`: The timer must be greater than 30.
- `timer <= 90`: The timer must be less than or equal to 90.

The `and` operator ensures both conditions are satisfied.

For example:

- `timer = 31` → Red
- `timer = 60` → Red
- `timer = 90` → Red

But `timer = 30` is not Red because it is handled by the Orange condition.

### 4. Handle all remaining cases

```python
return 'Invalid'
```

If none of the previous conditions match, the function returns `"Invalid"`.

This also handles values such as `5`, `20`, `91`, and `100`.

## Code

```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return 'Green'
        elif timer == 30:
            return 'Orange'
        elif timer > 30 and timer <= 90:
            return 'Red'
        return 'Invalid'
```

## Dry Run

Consider:

```python
timer = 60
```

| Step | Condition | Result |
|---|---|---|
| 1 | `timer == 0` | False |
| 2 | `timer == 30` | False |
| 3 | `timer > 30 and timer <= 90` | True |

Since the third condition is true:

```python
return 'Red'
```

**Final Output:**

```python
"Red"
```

### Another Dry Run

Consider:

```python
timer = 5
```

| Step | Condition | Result |
|---|---|---|
| 1 | `timer == 0` | False |
| 2 | `timer == 30` | False |
| 3 | `timer > 30 and timer <= 90` | False |

No condition matches, so execution reaches:

```python
return 'Invalid'
```

**Final Output:**

```python
"Invalid"
```

## Why Does It Work?

The problem provides four possible outcomes based on the timer value.

Our solution checks the three valid signal conditions individually.

- If the timer is `0`, it returns Green.
- If the timer is `30`, it returns Orange.
- If the timer is between `31` and `90`, it returns Red.
- Otherwise, it returns Invalid.

Because the conditions cover every valid case and the final return handles everything else, the solution produces the correct result.

## Algorithm

1. Check whether `timer` is equal to `0`.
2. If true, return `"Green"`.
3. Otherwise, check whether `timer` is equal to `30`.
4. If true, return `"Orange"`.
5. Otherwise, check whether `timer` is greater than `30` and less than or equal to `90`.
6. If true, return `"Red"`.
7. If none of the conditions match, return `"Invalid"`.

## Complexity Analysis

**Time Complexity: O(1)**

We perform at most three conditional checks.

The number of operations does not depend on the value of `timer`.

**Space Complexity: O(1)**

We use no additional data structures or variables that grow with the input.

## Concepts Used

- Conditional Statements
- if-elif-else
- Comparison Operators
- Logical Operators

## Python Features Used

- `if` to check the first condition.
- `elif` to check alternative conditions.
- `and` to combine two conditions.
- `return` to immediately return the required string.

## Key Takeaways

- Use `if-elif-else` when multiple mutually exclusive conditions need to be checked.
- The `and` operator requires both conditions to be true.
- A final `return` can handle all remaining cases.
- Simple condition-based problems can often be solved in O(1) time and O(1) space.

## Author

**Ramit Sarker**
