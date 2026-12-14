class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        def dp(i, goal) :
            if (i, goal) in memo :
                return memo[(i, goal)]
            num = nums[i]
            if i == n-1 :
                if num == goal and num == - goal :
                    return 2
                elif num == goal or num == -goal :
                    return 1
                return 0
            memo[(i, goal)] = dp(i+1, goal-num) + dp(i+1, goal+num)
            return memo[(i, goal)]
        
        return dp(0, target)