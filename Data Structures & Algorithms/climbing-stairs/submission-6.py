class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1 :
            return 1
        one, two = 1, 2
        for _ in range(n-2) :
            two, one = two + one, two
        return two