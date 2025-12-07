from typing import List
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0]*len(temperatures)
        
        for index, value in enumerate(temperatures):
            while stack and stack[-1][0] < value:
                stack_temp, stack_index = stack.pop()
                result[stack_index] = index - stack_index
            
            stack.append((value, index))
        return result




s = Solution()
print(s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))
print(s.dailyTemperatures([30,40,50,60]))
