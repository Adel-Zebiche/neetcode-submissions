class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [[[-1] for _ in range(n)] for _ in range(n)]

        maxi = 0
        start = 0
        for length in range(0, n) :
            for i in range(0, n-length) :
                if length == 0 :
                    dp[i][i+length] = True
                elif length == 1 :
                    dp[i][i+length] = s[i] == s[i+length]
                else :
                    dp[i][i+length] = (s[i] == s[i+length]) and (dp[i+1][i+length-1])
                if dp[i][i+length] and length > maxi :
                    maxi = length
                    start = i
       
        return s[start:start+maxi+1]
            
