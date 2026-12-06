class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        total = 0
        def grow(i, j) :
            nonlocal total
            while 0 <= i and j < n and s[i] == s[j] :
                i-=1
                j+=1
                total +=1
            
        for i in range(n) :
            grow(i, i)
            grow(i, i+1)
        
        return total
                