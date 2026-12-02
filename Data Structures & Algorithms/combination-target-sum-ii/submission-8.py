class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        def backtest(i, goal) :
            rem = goal - candidates[i]
            if rem < 0 :
                return []

            sortie = []
            if rem == 0 :
                sortie.append([candidates[i]])
            elif i+1 < len(candidates) :
                sortie += [[candidates[i]] + elt for elt in backtest(i+1, rem)]
                
            j = i+1

            while j < len(candidates) and candidates[j] == candidates[i]  :
                    j+=1

            if j < len(candidates) :
                sortie += backtest(j, goal)

            return sortie
            
        return backtest(0, target)