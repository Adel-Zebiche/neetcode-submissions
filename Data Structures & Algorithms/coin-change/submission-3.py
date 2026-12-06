class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dico = {}
        def dp(total) :
            if total not in dico :
                if total == 0 :
                    dico[total] = 0

                else :
                    mini = amount+1
                    for coin in coins :
                        if total - coin >= 0 : 
                            cand = dp(total-coin) 
                            if cand != -1 :
                                mini = min(mini, cand)
                    
                    if mini > amount :
                        dico[total] = -1
                    else :
                        dico[total] = 1 + mini
            return dico[total]

        return dp(amount)