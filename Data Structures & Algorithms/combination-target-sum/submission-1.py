class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, path = [], []
        def backtrack(i, goal, path) :

            if goal-nums[i] >= 0 :
                backtrack(i, goal-nums[i], path+[nums[i]])
                if goal-nums[i] == 0 :
                    res.append(path+[nums[i]])
            
            if i+1 < len(nums) :
                backtrack(i+1, goal, path)
                
        
        backtrack(0, target, [])
        return res

