class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        for i in range(n) :
            for j in range(n) :
                if nums[i] == nums[j] and 0 < abs(i-j) <=k :
                    return True
        return False