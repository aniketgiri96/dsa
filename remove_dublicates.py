"""
Remove duplicates from an array while preserving first occurrence order.

APPROACH (one pass, O(n) time, O(n) space):
- Use a set to remember which values we've already seen.
- Use a list to build the result in original order.
- For each element: if not in seen, add to seen and append to result.
- Only the first occurrence of each value is kept.
"""


def remove_dublicates(arr):
    # Set: O(1) lookup to check if we've seen this value before
    seen = set()
    # List: output in same order as input, duplicates removed
    result = []
    for x in arr:
        # First time we see x → record it and add to result
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


# Example: [1,2,3,1,2,4] → [1, 2, 3, 4]
print(remove_dublicates([1, 2, 3, 1, 2, 4]))
