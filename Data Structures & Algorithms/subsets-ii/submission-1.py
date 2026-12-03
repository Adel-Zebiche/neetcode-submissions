class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        def recurs(i, path) :
            if i == len(nums)-1 :
                return [[], [nums[i]]]

            elt = nums[i]
            sortie = []

            for sub in recurs(i+1, [elt] + path) :
                sortie.append([elt] + sub)
            j = i+1
            while j < len(nums) and nums[i] == nums[j] :
                j+=1
            
            if j < len(nums) :
                for sub in recurs(j, path) :
                    sortie.append(sub)
            else :
                sortie.append([])

            return sortie
        
        return recurs(0, [])

