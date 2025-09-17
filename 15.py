class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        n=len(nums)
        answer = []
        for i in range(n):
            if nums[i] > 0:
                break
            elif i > 0 and nums[i]==nums[i-1]:
                continue
            left , right = i+1, n-1
            while left < right:
                sums = nums[i] + nums[left] + nums[right]
                if sums == 0:
                    answer.append([nums[i] ,nums[left], nums[right]])
                    left, right = left + 1, right -1
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    while left < right and nums[right] == nums[right+1]:
                        right -=1
                elif sums < 0:
                    left += 1
                else:
                    right -=1
        return answer


                    


s=Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))
print(s.threeSum([0,1,1]))
print(s.threeSum([0,0,0]))