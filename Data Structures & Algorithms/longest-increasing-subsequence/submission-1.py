class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        dico = {}
       
        def dp(i) :
            if i in dico :
                return dico[i]
            if i >= len(nums) :
                return 0
            if i == len(nums) :
                dico[i] = 1
                return 1
            else :
                elt = nums[i]
                k = i+1
                maxi = 1
                while k < len(nums) :
                    if nums[k] > elt :
                        maxi = max(1 + dp(k),maxi)
                    k+=1
                dico[i] = maxi
            return maxi

        best = 1        
        for i in range(len(nums)) :
            best = max(best, dp(i))
        return best


            
                

            


