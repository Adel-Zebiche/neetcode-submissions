class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        last_seen = nums[0]
        write = 1
        for scan, elt in enumerate(nums):
            if elt != last_seen :
                nums[write] = elt
                write+=1
                last_seen = elt
        return write

            

