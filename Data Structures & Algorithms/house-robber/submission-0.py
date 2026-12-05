class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 2 :
            return max(nums)
        nums += [0, 0]
        a, b, c = 0, nums[0], nums[1]
        for i in range(2, len(nums)) :
            a, b, c = b, c, nums[i] + max(a, b)
        
        return c



