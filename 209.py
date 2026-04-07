from typing import List
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l=0
        smallest = float("inf")
        n = len(nums)
        total = 0
        for r in range(n):
            total += nums[r]

            while total >= target:
                smallest = min(smallest, r-l+1)
                total -= nums[l]
                l+=1
        
        if smallest==float("inf"):
            return 0
        return smallest

s = Solution()
print(s.minSubArrayLen(7, [2,3,1,2,4,3]))
print(s.minSubArrayLen(11, [1,1,1,1,1,1,1,1]))