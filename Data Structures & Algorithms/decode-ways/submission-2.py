class Solution:
    def numDecodings(self, s: str) -> int:
        d = {'1': 'A', '2': 'B', '3': 'C', '4': 'D', '5': 'E', '6': 'F', '7': 'G', '8': 'H', '9': 'I', '10': 'J', '11': 'K', '12': 'L', '13': 'M', '14': 'N', '15': 'O', '16': 'P', '17': 'Q', '18': 'R', '19': 'S', '20': 'T', '21': 'U', '22': 'V', '23': 'W', '24': 'X', '25': 'Y', '26': 'Z'}
        n = len(s)
        dico = {}
        def dp(i) :
            if i in dico :
                return dico[i]
            if i <= n-1 and s[i] == "0":
                dico[i] = 0
            elif i >= n-1 :
                dico[i] = 1
    
            elif s[i]+s[i+1] in d :
                dico[i] = dp(i+2) + dp(i+1)
            else :
                dico[i] = dp(i+1)
            return dico[i]
        
        return dp(0)
