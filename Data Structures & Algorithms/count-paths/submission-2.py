class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dico = {(m-1, n-1) : 1}

        def dp(i, j) :
            if (i,j) in dico :
                return dico[(i, j)]
            
            if i > m-1 or j > n-1 :
                dico[(i,j)] = 0
            else :
                dico[(i,j)] =  dp(i+1, j) + dp(i, j+1)
            return dico[(i,j)]
        
        return dp(0, 0)