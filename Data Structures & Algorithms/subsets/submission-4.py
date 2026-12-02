class Solution :
   
    def subsets(self, nums: List[int]) -> List[List[int]] :
        def recurs(i) :
            if i == len(nums) :
                return [[]]
            res = recurs(i+1)
            return res + [[nums[i]] + elt for elt in res]
        
        return recurs(0)
            
        