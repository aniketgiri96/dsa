"""
Move all zeros to the end of the array in-place (non-zeros keep relative order).

APPROACH (single pass, O(n) time, O(1) extra space):
- index = "write position" for the next non-zero.
- Scan with i: when nums[i] is non-zero, swap with nums[index] then advance index.
- Effect: non-zeros get compacted to the left; zeros end up at the end.
- One loop, in-place, order of non-zeros preserved.
"""


def move_zeros(nums):
    # Next slot where we want to place a non-zero (everything before this is non-zero)
    index = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            # Put this non-zero at index, move whatever was there to position i
            nums[index], nums[i] = nums[i], nums[index]
            index += 1
    return nums


# Example: [0,0,0,1,1,0,2,3,5,6] → non-zeros first, then zeros
print(move_zeros([0, 0, 0, 1, 1, 0, 2, 3, 5, 6]))
