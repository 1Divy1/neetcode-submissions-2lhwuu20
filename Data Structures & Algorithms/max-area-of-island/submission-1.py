class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0
        maxArea = 0
        rows = len(grid)
        cols = len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def dfs(r, c):
            nonlocal area
            if (r < 0 or r >= rows or 
                c < 0 or c >= cols or
                grid[r][c] == 0):
                return
            area += 1
            grid[r][c] = 0
            for dRow, dCol in directions:
                dfs(r + dRow, c + dCol)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    dfs(r, c) 
                    if area > maxArea:
                        maxArea = area
                    area = 0
        return maxArea