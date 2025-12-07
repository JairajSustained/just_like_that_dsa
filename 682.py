class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        l=[]
        for i in range(len(operations)):
            if operations[i] == "+":
                l.append(l[-1]+l[-2])
            elif operations[i] == "D":
                l.append(l[-1]*2)
            elif operations[i] == "C":
                l.pop()
            else:
                l.append(int(operations[i]))
        return sum(l)
                


s = Solution()
print(s.calPoints(["5","2","C","D","+"]))
print(s.calPoints(["5","-2","4","C","D","9","+","+"]))