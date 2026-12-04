class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n, m = len(board), len(board[0])
        def next(i, j) :
            if j == m-1:
                return (i+1, 0)
            else :
                return (i, j+1)
        
        def recurs(i, j, idx, seen) :
            letter = word[idx]
            if letter != board[i][j] :
                return False
            elif idx == len(word)-1 :
                return True
                  
            for a, b in [(i-1,j), (i,j+1), (i+1,j), (i,j-1)] :
                if 0 <= a <= n-1 and 0 <= b <= m-1 and (a,b) not in seen and board[a][b] == word[idx+1]:
                    if recurs(a, b, idx+1, seen + [(i,j)]) :
                        return True
            return False

        i, j = 0, 0
        while not ((i == n-1) and (j == m-1)) :
            if recurs(i, j, 0, []) :
                return True
            else :
                i, j = next(i, j)
        
        return recurs(i, j, 0, [])



