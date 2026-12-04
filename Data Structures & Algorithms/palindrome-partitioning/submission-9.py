class Solution:
    def partition(self, s: str) -> List[List[str]]:
       
        def recurs_pal(idx) :

            if idx == len(s) :
                 return [[]]
            
            sortie = []
            
            for j in range(idx, len(s)) :
                base = s[idx:j+1]
                if base == base[::-1] :
                    for elt in recurs_pal(j+1) :
                        sortie.append([base] + elt)
            return sortie

        return recurs_pal(0)            
            
            