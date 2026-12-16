class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n1, n2 = len(word1), len(word2)

        memo = [[-1]*(n2+1) for _ in range(n1+1)]
        memo[n1][n2] = 0
        def dp(i1, i2) :
            if memo[i1][i2] != -1 :
                return memo[i1][i2]
            if i2 == n2 :
                memo[i1][i2] = n1-i1
            elif i1 == n1 :
                memo[i1][i2] = n2-i2

            elif word1[i1] == word2[i2] :
                memo[i1][i2] = dp(i1+1, i2+1)
            else :
                memo[i1][i2] = 1 + min(dp(i1, i2+1), dp(i1+1, i2), dp(i1+1, i2+1))
            return memo[i1][i2]
        
        return dp(0, 0)
