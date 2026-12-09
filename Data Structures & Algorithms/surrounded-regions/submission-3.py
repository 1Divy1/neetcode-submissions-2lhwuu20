class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        visited = set()
        
        def dfs(r, c):
            if (r < 0 or c < 0 or r >= ROWS or c >= COLS or
                board[r][c] != 'O' or
                (r, c) in visited):
                return
            visited.add((r, c))
            for dr, dc in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
                dfs(r + dr, c + dc)

        for r in range(ROWS):
            for c in range(COLS):
                if ((r == 0 or c == 0 or r == ROWS - 1 or c == COLS - 1) and 
                board[r][c] == 'O'):
                    dfs(r, c)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O' and (r, c) not in visited:
                    board[r][c] = 'X'