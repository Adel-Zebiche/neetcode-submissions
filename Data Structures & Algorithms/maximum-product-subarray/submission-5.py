class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        overall = nums[0]
        mini, maxi = nums[0], nums[0]
        for i in range(1, n) :
            if nums[i] < 0 :
                mini, maxi = min(maxi*nums[i], nums[i]), max(mini*nums[i], nums[i])
            else :
                mini, maxi = min(mini*nums[i], nums[i]), max(maxi*nums[i], nums[i])
            overall = max(maxi, overall)

        return overall