class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)
        dico = {}
        def dp(i, j) :
            if i == len(text1) or j == len(text2) :
                return 0
            if (i,j) not in dico :
                
                if text1[i] == text2[j] :
                    dico[(i,j)] =  1 + dp(i+1, j+1)
                else :
                    dico[(i,j)] = max(dp(i, j+1), dp(i+1, j))
            return dico[(i,j)]
            
        return dp(0, 0)

                
