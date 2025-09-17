class Solution(object):
    def get_counter(self, string):
        d={}
        for i in string:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        return d

    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        d1=self.get_counter(ransomNote)
        d2=self.get_counter(magazine)
        for i in d1:
            if i in d2 and d1[i]<=d2[i]:
                continue
            else:
                return False
        return True
    

s=Solution()
print(s.canConstruct("bg","efjbdfbdgfjhhaiigfhbaejahgfbbgbjagbddfgdiaigdadhcfcj"))