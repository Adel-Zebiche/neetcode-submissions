class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
       
        dico = {}
        n = len(nums)
        def dp(i) :
            if i not in dico :
                maxi = 1
                for k in range(i+1, n) :
                    if nums[k] > nums[i] :
                        maxi = max(1 + dp(k),maxi)
                
                dico[i] = maxi
            return dico[i]

        
        return max(dp(i) for i in range(n))
        


            
                

            


