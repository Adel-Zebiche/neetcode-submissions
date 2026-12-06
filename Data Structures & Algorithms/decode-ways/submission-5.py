class Solution:
    def numDecodings(self, s: str) -> int:
       
        n = len(s)
        dico = {}
        def dp(i) :
            if i in dico :
                return dico[i]
            
            if i == n :
                dico[i] = 1

            elif s[i] == "0":
                dico[i] = 0
        
            else :
                dico[i] = dp(i+1)
                if i+1 < n and "10" <= s[i]+s[i+1] <="26" :
                    dico[i] += dp(i+2) 
            return dico[i]
        
        return dp(0)
