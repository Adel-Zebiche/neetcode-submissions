class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        
        def grow(i, j) :
            cpt = 0
            l, r = i, j
            while 0 <= l <= r < n and s[l] == s[r] :
                l-=1
                r+=1
                cpt +=1
            return cpt

        total = 0
        for i in range(n-1) :
            total += grow(i,i)
            total += grow(i, i+1)
        
        total += grow(n-1, n-1)
        return total
                