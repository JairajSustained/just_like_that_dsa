from typing import List
class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l=0
        num_arr = 0
        s = 0
        for r in range(len(arr)):
            s=s+arr[r]            
            if r-l+1 > k:
                s = s - arr[l]
                l+=1
            if r-l+1 == k and s/k >= threshold:
                num_arr+=1
            
            
        return num_arr





s = Solution()
print(s.numOfSubarrays([2,2,2,2,5,5,5,8],3,4))