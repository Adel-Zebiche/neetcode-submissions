class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 1 :
            return [nums]
        output = []
        for i, elt in enumerate(nums) :
                
                output.extend([elt] + perm for perm in self.permute(nums[:i] + nums[i+1:])) 
        return output
                
        

            
        