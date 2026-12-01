class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        m = len(board[0])
    
        rowCheck = {}
        for i in range(n):
            rowCheck = {}
            for j in range(m):
                if board[i][j] == ".":
                    continue
                if board[i][j] in rowCheck:
                    return False
                else:
                    rowCheck[board[i][j]] = 1
        colCheck = {}
        for c in range(m):
            colCheck = {}
            for r in range(n):
                if board[r][c] == ".":
                    continue
                if board[r][c] in colCheck:
                    return False
                else:
                    colCheck[board[r][c]] = 1
        
        for box in range(9):
            boxCheck = {}
            startRow = (box//3) * 3
            startCol = (box%3) * 3

            for r in range(startRow , startRow+3):
                for c in range(startCol,startCol+3):
                    if board[r][c] == ".":
                        continue
                    if board[r][c] in boxCheck:
                        return False
                    else:
                        boxCheck[board[r][c]] = 1
        return True