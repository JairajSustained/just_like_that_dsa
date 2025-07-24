def findClosestNumber(nums):
    """
    :type nums: List[int]
    :rtype: int
    """
    closest_number_to_zero = float("inf")
    smallest_number = float("inf")
    for i in nums:
        m = abs(i)
        if m < closest_number_to_zero:
            closest_number_to_zero = m
        elif m == closest_number_to_zero:
            if i < closest_number_to_zero:
                return closest_number_to_zero
            else:
                return i




print(findClosestNumber([2, -1, 1]))
print(findClosestNumber([-4, -2, 1, 4, 8]))
