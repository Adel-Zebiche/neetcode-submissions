class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        def factorial(i) :
            if i == 0 :
                return 1
            return i*factorial(i-1)
        
        return factorial(m+n-2) // (factorial(m-1) * factorial(n-1))