def longestCommonPrefix(strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        min_length = float("inf")
        for i in strs:
            if len(i) < min_length:
                min_length = len(i)
        if not strs:
            return ""
        for i in range(min_length):
            common_character = strs[0][i]
            for j in strs:
                if j[i] != common_character:
                    return strs[0][:i]
        return strs[0][:min_length]



print(longestCommonPrefix(["ab", "a"]))
