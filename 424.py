from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hash_map = defaultdict(int)
        n = len(s)
        l=0
        longest=0
        for r in range(n):
            hash_map[s[r]]+=1

            while (r-l+1) - max(hash_map.values()) > k:
                hash_map[s[l]]-=1
                l+=1
            longest = max(longest,r-l+1)

                        
        return longest
    
s = Solution()
print(s.characterReplacement("ABAB",2))