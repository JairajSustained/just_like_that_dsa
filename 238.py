from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_multiplier = 1
        right_multiplier = 1
        n = len(nums)
        left_array = [0] * n
        right_array = [9] * n
        answer = [0] * n
        for i in range(n):
            j = -i - 1
            left_array[i] = left_multiplier
            right_array[j] = right_multiplier
            left_multiplier = left_multiplier * nums[i]
            right_multiplier = right_multiplier * nums[j]

        for i in range(n):
            answer[i] = left_array[i] * right_array[i]
        return answer


s = Solution()
print(s.productExceptSelf([1, 2, 3, 4]))
print(s.productExceptSelf([-1, -1, 0, -3, -3]))
