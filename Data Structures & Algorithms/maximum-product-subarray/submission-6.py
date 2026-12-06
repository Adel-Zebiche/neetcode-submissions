class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        overall = nums[0]
        mini, maxi = nums[0], nums[0]
        for i in range(1, len(nums)) :
            cdd = {mini*nums[i], maxi*nums[i], nums[i]}
            mini, maxi = min(cdd), max(cdd)
            overall = max(maxi, overall)
          
        return overall