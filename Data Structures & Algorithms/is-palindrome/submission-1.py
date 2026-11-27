class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        li = [i for i in s if ((i >= '0' and i <= '9') or (i >= 'a' and i <= 'z'))]
        s = "".join(li)
        n = len(s)
        for i in range(n // 2):
            if s[i] != s[n - i - 1]:
                return False
        return True