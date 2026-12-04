class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(curr_opened, total_open, s) :
            if len(s) == 2*n :
                res.append(s)

            if total_open < n :
                backtrack(curr_opened+1, total_open+1, s + "(")
            if curr_opened > 0 :
                backtrack(curr_opened-1, total_open, s + ")")

            

        
        backtrack(0, 0, "")
        return res


