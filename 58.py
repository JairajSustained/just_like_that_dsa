class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        ans=[]
        left = 0
        right = len(matrix[0])
        top = 0
        botton = len(matrix)
        while left < right and top<botton:
            for i in range(left,right):
                ans.append(matrix[top][i])
            top+=1

            for i in range(top, botton):
                ans.append(matrix[i][right-1])
            right-=1
            
            if not(left < right and top < botton):
                break

            for i in range(right-1, left-1 ,-1): #* right-1 because right is length of row, left-1 because that won't be included.
                ans.append(matrix[botton-1][i])
            botton-=1

            for i in range(botton-1, top-1 ,-1):
                ans.append(matrix[i][left])
            left+=1
        return ans






s = Solution()
# print(s.spiralOrder([[1,2,3],[4,5,6],[7,8,9]]))
# print(s.spiralOrder([[1,2,3,4],[5,6,7,8],[9,10,11,12]]))
print(s.spiralOrder([[2,5,8],[4,0,-1]]))

[
    [2,5,8],
    [4,0,-1]
]