class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack = []
        for i in tokens:
            if i not in {"+", "-", "*", "/"}:
                stack.append(int(i))
            else:
                x = stack.pop()
                y = stack.pop()
                if i=="+":
                    stack.append(y+x)
                elif i=="-":
                    stack.append(y-x)
                elif i=="*":
                    stack.append(y*x)
                elif i=="/":
                    stack.append(int(y/x))
        return stack[0]

s = Solution()
print(s.evalRPN(["2","1","+","3","*"]))
print(s.evalRPN(["4","13","5","/","+"]))
print(s.evalRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]))