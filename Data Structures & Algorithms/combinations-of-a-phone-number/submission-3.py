class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "" :
            return []
        dico = { "2" : "abc", "3": "def", "4" : "ghi", "5" : "jkl", "6" : "mno", "7" : "pqrs", "8" : "tuv", "9" : "wxyz"}
        res = []

        def backtrack(i, path) :

            if i == len(digits) :
                res.append(path)
                return
            digit = (digits[i])
            for char in dico[digit] :
                backtrack(i+1, path+char)
        
        backtrack(0, "")
        return res
