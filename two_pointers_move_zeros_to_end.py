def move_zeros(nums):
    index = 0
    for i in range (len(nums)) :
        if nums[i] !=0:
            nums[index], nums[i] = nums[i], nums[index]
            index += 1
    return nums
print(move_zeros([0,0,0,1,1,0,2,3,5,6]))