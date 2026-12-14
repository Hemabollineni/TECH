def second_largest(nums):
    if len(nums) < 2:
        return -1

    first = second = float('-inf')

    for num in nums:
        if num > first:
            second = first
            first = num

        elif first > num > second:
            second = num

    return second if second != float('-inf') else -1


print(second_largest([10, 5, 20, 8, 20]))
print(second_largest([10, 10, 10]))
print(second_largest([4, 7, 2, 9, 5]))
print(second_largest([-5, -2, -10]))
