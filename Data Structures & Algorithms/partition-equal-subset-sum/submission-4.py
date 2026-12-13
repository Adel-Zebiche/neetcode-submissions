class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        dico = {}
        def rem(i, target) :
            if (i, target) in dico :
                return dico[(i, target)]
            if target == 0 :
                dico[(i, target)] = True
            elif i >= len(nums) or target < 0 :
                dico[(i, target)] = False
            else :
                dico[(i, target)] = rem(i+1, target-nums[i]) or rem(i+1, target)
            return dico[(i, target)]
        
        return rem(0, sum(nums)/2)
