class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        total = 0
        def grow(i, j) :
            nonlocal total
            l, r = i, j
            while 0 <= l <= r < n and s[l] == s[r] :
                l-=1
                r+=1
                total +=1
            
        for i in range(n-1) :
            grow(i,i)
            grow(i, i+1)
        
        grow(n-1, n-1)
        return total
                