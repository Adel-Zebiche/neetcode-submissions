class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res, path = [], []

        def backtrack(i):
            if i == len(s):
                res.append(path[:])
                return
            for j in range(i, len(s)):
                sub = s[i:j+1]
                if sub == sub[::-1]:
                    path.append(sub)
                    backtrack(j + 1)
                    path.pop()

        backtrack(0)
        return res