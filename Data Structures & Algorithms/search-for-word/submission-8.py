class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n, m = len(board), len(board[0])
       
        def recurs(i, j, idx, seen) :
            
            if word[idx] != board[i][j] :
                return False
            elif idx == len(word)-1 :
                return True

            tmp = board[i][j]
            board[i][j] = "#"   
            for a, b in [(i-1,j), (i,j+1), (i+1,j), (i,j-1)] :
                if 0 <= a <= n-1 and 0 <= b <= m-1  :
                    if recurs(a, b, idx+1, seen + [(i,j)]) :
                        return True
            board[i][j] = tmp
            return False

        for i in range(n) :
            for j in range(m) :
                if recurs(i, j, 0, []) :
                    return True
        return False



