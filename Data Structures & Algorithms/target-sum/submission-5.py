class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        def dp(i, goal) :
            if (i, goal) in memo :
                return memo[(i, goal)]
            if i == n :
                if goal == 0 :
                    return 1
                else :
                    return 0
            num = nums[i]
            memo[(i, goal)] = dp(i+1, goal-num) + dp(i+1, goal+num)
            return memo[(i, goal)]
        
        return dp(0, target)