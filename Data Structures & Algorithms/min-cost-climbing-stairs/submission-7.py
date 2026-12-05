class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        first, second = 0, 0
        for i in range(1, len(cost)) :
            first, second = second, min((first + cost[i-1]), (second + cost[i]))
        
        return second
