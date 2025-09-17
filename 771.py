class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        jewels = set(jewels)
        result = {}
        for i in stones:
            if i in result:
                result[i]+=1
            else:
                result[i]=1
        count=0
        for i in jewels:
                count = count + result.get(i,0)
        return count

s=Solution()
print(s.numJewelsInStones("aA", "aAAbbbb"))
print(s.numJewelsInStones("z","ZZ"))