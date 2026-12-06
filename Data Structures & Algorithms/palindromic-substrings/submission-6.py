class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        total = 0

        for center in range(2*n-1) :
            l = center // 2
            r = l + center % 2
            while 0 <= l and r < n and s[l] == s[r] :
                l-=1
                r+=1
                total+=1
        return total