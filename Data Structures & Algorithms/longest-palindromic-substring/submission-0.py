class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxLen = 0
        res = ''
        def expand(l,r):
            nonlocal maxLen, res
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if r - l - 1 > maxLen:
                res = s[l + 1: r]
                maxLen = r - l - 1

        for i in range(len(s)):
            expand(i,i)
            expand(i, i + 1)
        return res
            