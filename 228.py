from turtle import pos


class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        prefix = []
        postfix = []
        ans = []
        #* Prefix
        for i in range(len(nums)):
            if i==0:
                prefix.append(nums[i])
            else:
                prefix.append(nums[i]*prefix[i-1])
        #* Postfix
        for i in range(len(nums)-1,1,-1):
            if i==len(nums)-1:
                postfix.append(nums[i])
            else:
                postfix.append(nums[i]*postfix[i-1])
        return prefix,postfix


s=Solution()
s.productExceptSelf([1,2,3,4])
s.productExceptSelf([-1,1,0,-3,3])





s=Solution()
print(s.productExceptSelf([1,2,3,4]))
print(s.productExceptSelf([-1,1,0,-3,3]))
