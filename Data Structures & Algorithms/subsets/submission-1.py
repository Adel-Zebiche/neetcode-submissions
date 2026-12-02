class Solution :
   
    def subsets(self, nums: List[int]) -> List[List[int]]:
        self.output = []
        def recurs(i) :
            sortie = [[nums[i]]]
            if i+1 < len(nums) :
                for elt in recurs(i+1) :
                    sortie.append([nums[i]] + elt)
            self.output += sortie
            return self.output
        recurs(0) 
        
        return self.output + [[]]

            
        