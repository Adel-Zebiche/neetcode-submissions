class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n1, n2 = len(word1), len(word2)

        memo = [[-1]*(n2+1) for _ in range(n1+1)]
        memo[n1][n2] = 0
        for i1 in range(n1) :
            memo[i1][n2] = n1-i1
        for i2 in range(n2) :
            memo[n1][i2] = n2-i2

        for i1 in range(n1-1, -1, -1) :
            for i2 in range(n2-1, -1, -1) :
                if word1[i1] == word2[i2] :
                    memo[i1][i2] = memo[i1+1][i2+1]
                else :
                    memo[i1][i2] = 1 + min(memo[i1][i2+1], memo[i1+1][i2], memo[i1+1][i2+1])


           
        return memo[0][0]
