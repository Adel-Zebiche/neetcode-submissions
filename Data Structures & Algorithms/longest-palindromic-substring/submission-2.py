class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxi = 0
        for i in range(len(s)) :
            end = len(s)-1 
            if maxi < end-i+1 :
                letter = s[i]
                
                while end > i and s[i:end+1] != s[end : (i-1 if i > 0 else None) :-1] :
                    end-=1
                
                if end-i+1 > maxi :
                    output = s[i:end+1]
                    maxi = end-i+1
            
        return output
