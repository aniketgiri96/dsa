"""
Find two indices such that their values add up to target (Two Sum).

APPROACH (single pass, O(n) time, O(n) space):
- For each number, we need its complement: complement = target - num.
- Use a hashmap: value → index. As we scan, check if complement was seen.
- If complement is in the map, we have two indices that sum to target.
- Otherwise store current num and its index for later lookups.
"""


def two_sum(nums, target):
    # Map: value → index (so we can return indices when we find a pair)
    seen = {}
    for i, num in enumerate(nums):
        # The number we need to have seen earlier to form target with num
        diff = target - num
        if diff in seen:
            # We saw diff at index seen[diff]; with num at i we get target
            return [seen[diff], i]
        # Remember we saw num at index i for future iterations
        seen[num] = i


# Example: nums=[2,7,15,11], target=9 → 2+7=9 → indices [0, 1]
print(two_sum([2, 7, 15, 11], 9))
