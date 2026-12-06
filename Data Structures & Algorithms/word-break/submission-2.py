class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        setdict = set(wordDict)
        dico = {}
        def recurs(i) :
            if i in dico :
                return dico[i]
            
            if i == n :
                dico[i] = True
                return dico[i]
            j = i

            while j < n :
                if s[i : j+1] in setdict and recurs(j+1) :
                    dico[i] = True
                    return dico[i]
                j+=1
            
            dico[i] = False
            return dico[i]
            
        return recurs(0)