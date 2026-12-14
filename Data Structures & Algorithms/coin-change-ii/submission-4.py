class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dico = {}
        def dp(i, goal) :
            if (i, goal) in dico :
                return dico[(i, goal)]
            rem = goal-coins[i]
            if rem == 0 :
                dico[(i, goal)] = 1
            elif rem < 0 :
                return 0
            elif rem > 0 :
                dico[(i, goal)] = 0
                for j in range(i, len(coins)) :
                    if rem-coins[j] >= 0 :
                        dico[(i, goal)] += dp(j, rem)
            
            return dico[(i, goal)]
                 
        som = 0
        for i in range(len(coins)) :
            som += dp(i, amount)
        if amount == 0 :
            return 1
        return som