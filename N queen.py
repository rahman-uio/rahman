def solveNQueens(n):
    def backtrack(row=0, cols=set(), diag1=set(), diag2=set(), board=[]):
        if row == n:
            solutions.append([''.join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            board.append(['.'] * n)
            board[-1][col] = 'Q'
            backtrack(row + 1, cols, diag1, diag2, board)
            board.pop()
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    solutions = []
    backtrack()
    return solutions
