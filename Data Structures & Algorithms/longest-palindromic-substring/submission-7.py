class Solution:    #Manacher algorithm
    def longestPalindrome(self, s: str) -> str:
        t = "#" + "#".join(s) + "#"          # "abba" -> "#a#b#b#a#"
        n = len(t)
        p = [0] * n                          # p[i] = palindrome radius centered at t[i]
        c = r = 0                            # center and right edge of the rightmost palindrome

        for i in range(n):
            if i < r:
                p[i] = min(r - i, p[2 * c - i])      # reuse the mirror position
            while i - p[i] - 1 >= 0 and i + p[i] + 1 < n and t[i - p[i] - 1] == t[i + p[i] + 1]:
                p[i] += 1                             # expand naively
            if i + p[i] > r:
                c, r = i, i + p[i]

        k = max(range(n), key=lambda i: p[i])
        start = (k - p[k]) // 2
        return s[start:start + p[k]]