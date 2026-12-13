class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dico = {}
       
        def dp(i) :
            if i not in dico :
                elt = nums[i]
                maxi = 1
                for k in range(i+1, len(nums)) :
                    if nums[k] > elt :
                        maxi = max(1 + dp(k),maxi)
                dico[i] = maxi
            return dico[i]

        best = dp(0)       
        for i in range(1, len(nums)) :
            best = max(best, dp(i))
        return best


            
                

            


