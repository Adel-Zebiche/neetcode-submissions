class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 1 :
            return [nums]
        output = []
        for i, elt in enumerate(nums) :
                
                # if i == len(nums)-1 :
                #     for perm in self.permute(nums[:len(nums)-1]) :
                #         output.append([elt] + perm )
                # elif i == 0 :
                #     for perm in self.permute(nums[1:]) :
                #         output.append([elt] + perm) 
                #else :
                for perm in self.permute(nums[:i] + nums[i+1:]) :
                    output.append([elt] + perm) 
        return output
                
        

            
        