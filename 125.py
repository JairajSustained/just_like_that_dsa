class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char for char in s if char.isalnum())
        s = s.lower()
        n = len(s)
        left = 0
        right = n - 1
        while left <= right:
            if s[left] != s[right]:
                return False
            else:
                left += 1
                right -= 1
                continue

        return True


s = Solution()
print(s.isPalindrome("A man, a plan, a canal: Panama"))
print(s.isPalindrome("race a car"))
print(s.isPalindrome(" "))
