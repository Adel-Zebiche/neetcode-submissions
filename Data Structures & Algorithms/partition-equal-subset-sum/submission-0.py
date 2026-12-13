class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)/2
        n = len(nums)

        def rem(i, target) :
            if target == 0 :
                return True
            if i >= n :
                return False
            
            return rem(i+1, target-nums[i]) or rem(i+1, target)
        
        return rem(0, total)
