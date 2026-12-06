class Solution:
    def longestPalindrome(self, s: str) -> str:
        lo, hi = 0, 0

        def grow(l, r):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            return l + 1, r - 1

        for i in range(len(s)):
            for l, r in (grow(i, i), grow(i, i + 1)):   # odd and even centers
                if r - l > hi - lo:
                    lo, hi = l, r
        return s[lo:hi + 1]