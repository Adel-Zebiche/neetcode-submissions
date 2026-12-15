class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        l1, l2 = len(s1), len(s2)
        if l1 + l2 != len(s3) :
            return False

        memo = [[-1]*(l2+1) for _ in range(l1+1)]
        memo[l1][l2] = True

        for i2 in range(l2-1, -1, -1) :
            cdd2 = s2[i2] == s3[l1+i2] and memo[l1][i2+1]  
            memo[l1][i2] =  cdd2
        
        for i1 in range(l1-1, -1, -1) :
            for i2 in range(l2, -1, -1) :
                cdd1 = s1[i1] == s3[i1+i2] and memo[i1+1][i2]
                cdd2 = i2 < l2 and s2[i2] == s3[i1+i2] and memo[i1][i2+1]
                memo[i1][i2]= cdd1 or cdd2

        return memo[0][0]
        