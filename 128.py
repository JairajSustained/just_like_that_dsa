class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        #* sort the list
        nums.sort()

        #* now take two pointers, first, and second
        length_array = []
        length = 1
        if len(nums)==1:
            return 1
        elif len(nums)==0:
            return 0
        for i in range(1,len(nums)):
            if nums[i] == (nums[i-1]+1):
                length+=1
            elif nums[i] == nums[i-1]:
                continue
            elif nums[i] != nums[i-1]+1:
                length_array.append(length)
                length=1
        length_array.append(length)
        return max(length_array)

s = Solution()
print(s.longestConsecutive([100,4,200,1,3,2]))
print(s.longestConsecutive([0,3,7,2,5,8,4,6,0,1]))
print(s.longestConsecutive([1,0,1,2]))
print(s.longestConsecutive([9,1,4,7,3,-1,0,5,8,-1,6]))