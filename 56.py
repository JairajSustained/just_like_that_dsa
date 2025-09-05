from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i:i[0])
        answer = [intervals[0]]
        for start, end in intervals[1:]:
            #* Last End would be last element's last element
            last_end = answer[-1][1]

            if start<=last_end:
                answer[-1][1] = max(last_end,end)
            else:
                answer.append([start,end])


        return answer


s = Solution()
assert s.merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
print(s.merge([[1, 4], [4, 5]]))
print(s.merge([[1, 4], [0, 4]]))
print(s.merge([[1, 4], [0, 0]]))
