from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        answer = []
        answer.extend(matrix[0])
        n = len(matrix[0])
        answer.append(matrix[1][n - 1])
        answer.append(matrix[2][n - 1])
        i = n - 2
        while i >= 0:
            answer.append(matrix[2][i])
            i = i - 1
        j=0
        while j < n-1:
            answer.append(matrix[1][j])
            j+=1
        return answer


s = Solution()
# print(s.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
# print(s.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
assert s.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
assert s.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [
    1,
    2,
    3,
    4,
    8,
    12,
    11,
    10,
    9,
    5,
    6,
    7,
]
