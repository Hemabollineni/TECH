def move_zeros(nums):
    last_non_zero_found_at = 0

    # Move non-zero elements to the front
    for current in range(len(nums)):
        if nums[current] != 0:
            nums[last_non_zero_found_at] = nums[current]
            last_non_zero_found_at += 1

    # Fill remaining positions with zeros
    for i in range(last_non_zero_found_at, len(nums)):
        nums[i] = 0

    return nums


print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([0, 0, 5, 0, 2]))
print(move_zeros([0, 0, 0]))
print(move_zeros([1, 2, 3]))