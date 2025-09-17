class Solution(object):
    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        left = 0
        right = len(s)-1

        while left<=right:
            s[left],s[right]=s[right],s[left]
            right-=1
            left+=1
        return s

s=Solution()
print(s.reverseString(["h","e","l","l","o"]))
print(s.reverseString(["H","a","n","n","a","h"]))