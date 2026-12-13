class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        def rem(i, target) :
            if target == 0 :
                return True
            if i >= len(nums) or target < 0 :
                return False
            return rem(i+1, target-nums[i]) or rem(i+1, target)
        
        return rem(0, sum(nums)/2)
