class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        s = set(s)
        t = set(t)
        g = ""
        d = 0
        if len(s) < len(t):
            for a in t:
                if g < a:
                    for b in s:
                        if b == a:
                            g = a
                            d = d + 1
                            break
                if d == len(s):
                    return True
                else:
                    return False
        else:
            return False
