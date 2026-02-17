"""
Find the second largest element in an array.

APPROACH (single-pass, O(n)):
- Track only two values: the current largest (first) and the current second-largest (second).
- Walk through the array once. For each element:
  1. If it's bigger than first → it becomes the new largest; old largest becomes second.
  2. Else if it's between first and second → it becomes the new second-largest.
- No need to sort or use extra space; one loop is enough.
"""


def second_largest(arr):
    # Need at least 2 elements for a "second" largest
    if len(arr) < 2:
        return None

    # Start with smallest possible values so any real number will update them
    first = second = float("-inf")

    for num in arr:
        # New largest: current largest becomes second, num becomes first
        if num > first:
            second = first
            first = num
        # Larger than current second but not larger than first → new second
        elif first > num > second:
            second = num

    return second


print(second_largest([5, 10, 15, 3, 8, 12]))  # 12