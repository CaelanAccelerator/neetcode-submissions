class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l,r = 0,0
        dct = defaultdict(int)
        maxf = 0
        while r < len(s):
            dct[s[r]] += 1
            maxf = max(maxf, dct[s[r]])
            while l <= r and maxf + k < r - l + 1:
                dct[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
            r += 1
        return res