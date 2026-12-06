class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return max(nums)

        a, b = nums[0], nums[0]      # path 1: rob house 0 (houses 0, 2..n-2)
        a2, b2 = 0, nums[1]          # path 2: skip house 0 (houses 1..n-1)
        for i in range(2, n):
            if i < n - 1:
                a, b = b, max(b, a + nums[i])
            a2, b2 = b2, max(b2, a2 + nums[i])

        return max(b, b2)