class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 3 :
            return max(nums)

        a, b = nums[0], nums[0]
        for i in range(2, len(nums)-1) :
            a, b = b, max(b, a+nums[i])
        
        a2, b2 = 0, nums[1]
        for j in range(2, len(nums)) :
            a2, b2 = b2, max(b2, a2 +nums[j])
        
        
        return max(b, b2)

    #un cas tu le prend forcément, un cas tu le prends pas