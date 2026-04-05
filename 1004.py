from typing import List

class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        l = 0
        max_zeros=0
        max_w = 0

        for r in range(len(nums)):
            if nums[r]==0 and max_zeros <= k:
                max_zeros += 1
            while max_zeros > k:
                if nums[l]==0:
                    max_zeros-=1
                l=l+1

            max_w = max(max_w,r-l+1)
        return max_w


        
s=Solution()
print(s.longestOnes([1,1,1,0,0,0,1,1,1,1,0],2))

