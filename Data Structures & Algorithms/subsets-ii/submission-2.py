class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        def recurs(i) :
            if i == len(nums)-1 :
                return [[], [nums[i]]]
            elt = nums[i]
            sortie = []

            for sub in recurs(i+1) :
                sortie.append([elt] + sub)
            j = i+1
            while j < len(nums) and nums[i] == nums[j] :
                j+=1
            
            if j < len(nums) :
                sortie.extend(recurs(j))
            else :
                sortie.append([])

            return sortie
        
        return recurs(0)

