class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1 for _ in range(amount+1)]
        dp[0] = 0
       
        for i in range(1, amount+1) :
            mini = i+1
            for coin in coins :
                if i - coin >= 0 :
                    if dp[i-coin] != -1 :
                        mini = min(mini, dp[i-coin])
            if mini == i+1 :
                dp[i] = -1
            else :
                dp[i] = 1 + mini
        
        return dp[amount]