from typing import List
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        l = 0
        max_avg = float("-inf")
        total_sum = 0
        for r in range(len(nums)):
            total_sum += nums[r]

            if r-l+1 > k:
                total_sum -= nums[l]
                l+=1
            if r-l+1 ==k:
                max_avg = max(max_avg,total_sum/k)
        return max_avg

s = Solution()
print(s.findMaxAverage([1,12,-5,-6,50,3],4))