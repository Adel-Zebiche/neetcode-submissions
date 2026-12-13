class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dico = {}
       
        def dp(i) :
            if i in dico :
                return dico[i]
            else :
                elt = nums[i]
                maxi = 1
                for k in range(i+1, len(nums)) :
                    if nums[k] > elt :
                        maxi = max(1 + dp(k),maxi)
                dico[i] = maxi
            return maxi

        best = 1        
        for i in range(len(nums)) :
            best = max(best, dp(i))
        return best


            
                

            


