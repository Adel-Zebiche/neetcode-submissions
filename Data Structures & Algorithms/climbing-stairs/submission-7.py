class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 1, 2
        for _ in range(n-1) :
            two, one = two + one, two
        return one