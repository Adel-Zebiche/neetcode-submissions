class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        last_seen = nums[0]
        write = 1
        for scan, elt in enumerate(nums):
            if elt != nums[write-1] :
                nums[write] = elt
                write+=1
        return write

            

