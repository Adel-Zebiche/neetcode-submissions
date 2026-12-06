class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)

        l, r = int(s[-1] != '0'), 1
        for i in range(n-2, -1, -1) :
            if s[i] == "0" :
                l, r = 0, l
            else :
                l, r = l + (r if (i+1 < n and "10" <= s[i:i+2] <= "26") else 0), l
        
        return l
                
            