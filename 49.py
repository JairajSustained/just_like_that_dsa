from collections import defaultdict, Counter
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        result = defaultdict(list)
        for i in strs:
            value = sorted(i)
            result[tuple(value)].append(i)
        return result.values()



s=Solution()
print(s.groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
print(s.groupAnagrams(["a"]))