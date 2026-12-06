class Solution:
    def numDecodings(self, s: str) -> int:
       
        n = len(s)
        dico = {}
        def dp(i) :
            if i in dico :
                return dico[i]
            if i <= n-1 and s[i] == "0":
                dico[i] = 0
            elif i >= n-1 :
                dico[i] = 1
    
            elif "10" <= s[i]+s[i+1] <="26" :
                dico[i] = dp(i+2) + dp(i+1)
            else :
                dico[i] = dp(i+1)
            return dico[i]
        
        return dp(0)
