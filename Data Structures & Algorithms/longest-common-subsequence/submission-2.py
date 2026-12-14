class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)
        store = [n1*[-1] for _ in range(n2)]
        def dp(i, j) :
            if i == n1 or j == n2 :
                return 0
            if store[j][i] == -1 :
                if text1[i] == text2[j] :
                    store[j][i] =  1 + dp(i+1, j+1)
                else :
                    store[j][i] = max(dp(i, j+1), dp(i+1, j))
            return store[j][i]

        return dp(0, 0)

                
