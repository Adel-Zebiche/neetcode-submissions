class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        store = [len(prices)*[-1] for _ in range(2)]
        def dp(i, state) :
            if i >= len(prices) :
                return 0
            if store[state][i] == -1 :
                if state == 0 :
                    store[state][i] = max(-prices[i] + dp(i+1, 1), dp(i+1, 0))
                else :
                    store[state][i] = max(prices[i] + dp(i+2, 0), dp(i+1, 1))
            return store[state][i]
        return dp(0, 0) 