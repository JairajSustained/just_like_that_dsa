class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        mapping = {
            "(":")",
            "[":"]",
            "{":"}"
        }
        stack = []
        for i in s:
            if i in mapping:
                stack.append(i)
            else:
                if stack:
                    top = stack.pop()
                    if mapping[top] == i:
                        continue
                    else:
                        return False
                else:
                    return False
            
        return not stack
    
s = Solution()
print(s.isValid("([])"))
print(s.isValid("()"))
print(s.isValid("([)]"))   # False
print(s.isValid("{[]}"))   # True
print(s.isValid("("))      # False
print(s.isValid(")"))      # False
print(s.isValid("((()))")) # True
print(s.isValid("(()"))    # False