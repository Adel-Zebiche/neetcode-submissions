class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        output = []
        def recurs_pal(idx) :
            letter = s[idx]
            sortie = []
            if idx == len(s)-1 :
                return [[s[-1]]]
            
            for j in range(idx, len(s)) :
                base = s[idx:j+1]
                reverse = ""
                for i in range(len(base)-1, -1, -1) :
                    reverse += base[i]
                if base == reverse :
                    if j+1 == len(s) :
                        sortie.append([base])
                    else :
                        for elt in recurs_pal(j+1) :
                            sortie.append([base] + elt)
            return sortie

        return recurs_pal(0)            
            
            