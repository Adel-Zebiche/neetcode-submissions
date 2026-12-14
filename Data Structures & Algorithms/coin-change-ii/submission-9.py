class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        n = len(coins)
        
        def dp(i, goal) :
            if goal == 0 :
                return 1
            if goal < 0 or i == n :
                return 0
            if (i, goal) in memo :
                return memo[(i, goal)]
            res = dp(i, goal-coins[i]) + dp(i+1, goal)
            memo[(i, goal)] = res
            return memo[(i, goal)]
        
        return dp(0, amount)

