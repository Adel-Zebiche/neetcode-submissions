class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        last_seen = nums[0]
        write = 1
        n = len(nums)
        for scan in range(1, n) :
            if nums[scan] != last_seen :
                nums[write] = nums[scan]
                write+=1
                last_seen = nums[scan]
        return write

            

