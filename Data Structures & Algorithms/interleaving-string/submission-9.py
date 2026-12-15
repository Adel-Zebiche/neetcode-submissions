class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        l1, l2 = len(s1), len(s2)

        if l1 + l2 != len(s3) :
            return False
        memo = {}
        def dp(i1, i2) :
            if i1 == l1 and i2 == l2 :
                return True
            if (i1, i2) in memo :
                return memo[(i1, i2)]

            if i1 < l1 and s1[i1] == s3[i1+i2] and i2 < l2 and s2[i2] == s3[i1+i2] :
                memo[(i1, i2)] = dp(i1+1, i2) or dp(i1, i2+1)
            elif i2 < l2 and s2[i2] == s3[i1+i2] :
                memo[(i1, i2)] = dp(i1, i2+1)
            elif i1 < l1 and s1[i1] == s3[i1+i2] :
                memo[(i1, i2)] = dp(i1+1, i2)
            else :
                memo[(i1, i2)] = False
            return memo[(i1, i2)]
        return dp(0, 0)
                    