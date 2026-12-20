# 349. Intersection of Two Arrays

## Problem

Given two integer arrays `nums1` and `nums2`, return their intersection.

The intersection contains elements that are present in **both arrays**.

There is one important condition: **every element in the result must be unique**.

The order of the result does not matter.

For example:

```python
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
```

The common element is `2`.

Even though `2` appears twice in both arrays, we include it only once.

## Examples

**Example 1:**

```python
Input: nums1 = [1, 2, 2, 1], nums2 = [2, 2]
Output: [2]
```

**Example 2:**

```python
Input: nums1 = [4, 9, 5], nums2 = [9, 4, 9, 8, 4]
Output: [9, 4]
```

Explanation:

The common elements are `4` and `9`.

Both `[4, 9]` and `[9, 4]` are accepted.

## Approach: Sets + Set Intersection

We can solve this problem directly using Python's **set** data structure.

A set is a collection that:
- Stores only unique elements.
- Automatically removes duplicates.
- Supports operations such as union, intersection, and difference.

Our solution uses two sets and the intersection operator `&`.

### 1. Convert both arrays into sets

```python
nums1 = set(nums1)
nums2 = set(nums2)
```

We convert both input arrays into sets.

For example:

```python
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
```

After conversion:

```python
nums1 = {1, 2}
nums2 = {2}
```

Notice that duplicates are automatically removed.

### 2. Find the intersection

```python
nums1 & nums2
```

The `&` operator performs set intersection.

It returns elements that exist in both sets.

For our example:

```python
{1, 2} & {2}
```

Result:

```python
{2}
```

### 3. Convert the result into a list

```python
return list(nums1 & nums2)
```

The problem requires an array (Python list), so we convert the resulting set into a list.

Final result:

```python
[2]
```

## Code

```python
class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1 = set(nums1)
        nums2 = set(nums2)
        return list(nums1 & nums2)
```

## Dry Run

Consider:

```python
nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]
```

### Step 1: Convert nums1 into a set

```python
nums1 = set([4, 9, 5])
```

Result:

```python
nums1 = {4, 9, 5}
```

### Step 2: Convert nums2 into a set

```python
nums2 = set([9, 4, 9, 8, 4])
```

Result:

```python
nums2 = {9, 4, 8}
```

Duplicates are removed automatically.

### Step 3: Perform intersection

```python
nums1 & nums2
```

We compare both sets:

| Element | Present in nums1? | Present in nums2? | Included? |
|---|---|---|---|
| 4 | Yes | Yes | Yes |
| 9 | Yes | Yes | Yes |
| 5 | Yes | No | No |
| 8 | No | Yes | No |

The intersection is:

```python
{4, 9}
```

### Step 4: Convert into a list

```python
list({4, 9})
```

Final Output:

```python
[4, 9]
```

The order may differ because sets are unordered.

## Why Does It Work?

The problem asks us to find elements that exist in both arrays, without duplicates.

Sets are particularly useful here because they automatically remove duplicate elements.

After converting both arrays into sets:

- Every element appears only once.
- The intersection operator `&` keeps only elements present in both sets.

Therefore, the resulting set contains exactly the unique common elements.

Converting that set into a list gives the required answer.

## Algorithm

1. Convert `nums1` into a set.
2. Convert `nums2` into a set.
3. Perform set intersection using `&`.
4. Convert the resulting set into a list.
5. Return the list.

## Complexity Analysis

Let:
- `n` = length of `nums1`
- `m` = length of `nums2`

**Time Complexity: O(n + m) average**

- Converting `nums1` into a set takes O(n) average time.
- Converting `nums2` into a set takes O(m) average time.
- Finding the intersection takes O(min(n, m)) average time, with expected constant-time hash lookups.

Therefore, the overall average time complexity is **O(n + m)**.

**Space Complexity: O(n + m)**

We create two sets to store the unique elements from both arrays.

The result list can also contain up to `min(n, m)` elements.

Therefore, the overall auxiliary space complexity is **O(n + m)**.

## Concepts Used

- Sets
- Hashing
- Set Intersection
- Duplicate Removal
- Type Conversion

## Python Features Used

- `set()` to convert a list into a set.
- `&` to perform set intersection.
- `list()` to convert a set into a list.

## Key Takeaways

- Sets automatically remove duplicate elements.
- The `&` operator finds common elements between two sets.
- Set intersection is useful when we need unique common elements.
- Converting the result into a list satisfies the required return type.
- Python provides built-in set operations that can simplify array problems significantly.

## Author

**Ramit Sarker**
