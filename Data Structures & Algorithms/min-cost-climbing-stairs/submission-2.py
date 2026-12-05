class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dico = {n-1 : cost[-1], n-2 : cost[-2], n : 0, n+1 : 0}
        def dp(idx) :
            if idx+1 not in dico :
                dico[idx+1] = dp(idx+1)
            if idx+2 not in dico    :
                dico[idx+2] == dp(idx+2)
            return cost[idx] + min(dico[idx+1], dico[idx+2])
        
        return min(dp(0), dp(1))