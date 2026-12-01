class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write = 1
        for elt in nums:
            if elt != nums[write-1] :
                nums[write] = elt
                write+=1
        return write

            

