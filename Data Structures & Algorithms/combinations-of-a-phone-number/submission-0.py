class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "" :
            return []
        dico = { 2 : ["a", "b", "c"], 3: ["d", "e", "f"], 4 : ["g", "h", "i"], 5 : ["j", "k", "l"], 6 : ["m", "n", "o"], 7 : ["p", "q", "r", "s"], 8 : ["t", "u", "v"], 9 : ["w", "x", "y", "z"]}
        res = []

        def backtrack(i, path) :

            if i == len(digits) :
                res.append(path[:])
                return

            digit = int(digits[i])
            for char in dico[digit] :
                backtrack(i+1, path+char)
        
        backtrack(0, "")
        return res
