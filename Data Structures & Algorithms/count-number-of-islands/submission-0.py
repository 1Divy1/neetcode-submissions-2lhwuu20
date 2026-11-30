class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        rows = len(grid)
        cols = len(grid[0])

        def dfs(row, col):
            if (row < 0 or row >= rows or 
                col < 0 or col >= cols or
                grid[row][col] != '1'):
                return

            grid[row][col] = '#'

            dfs(row - 1, col)  # North
            dfs(row + 1, col)  # South
            dfs(row, col - 1)  # West
            dfs(row, col + 1)  # East

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == '1':
                    dfs(row, col)
                    res += 1
        return res