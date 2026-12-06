class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dico = {}
        def recurs(i) :
            if i in dico :
                return dico[i]
            
            if s[i:n] in wordDict :
                dico[i] = True
                return dico[i]
            j = i

            while j < n :
                if s[i : j+1] in wordDict and recurs(j+1) :
                    dico[i] = True
                    return dico[i]
                j+=1
            
            dico[i] = False
            return dico[i]
            
        return recurs(0)