class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        max_left = []
        left = 0
        right = 0
        max_right = []
        for i in height:
            left = max(left,i)
            max_left.append(left)

        for i in height[::-1]:
            right = max(right,i)
            max_right.append(right)
        max_right = max_right[::-1]

        summ = 0
        for i in range(len(height)):
            pot = min(max_left[i],max_right[i]) - height[i]
            summ += max(0,pot)
        return summ



s = Solution()
print(s.trap([0,1,0,2,1,0,1,3,2,1,2,1]))