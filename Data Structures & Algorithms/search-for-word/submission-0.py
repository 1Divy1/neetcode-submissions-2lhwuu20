class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        # Time: O(m * (4^n)), m = grid cells, n = word length - looks bad but it's quicker in reality due to pruning (1st if statement)
        # Space: O(n)

        seen = set()
        hBound = len(board)
        vBound = len(board[0])

        def backtrack(i, row, col):
            
            # base case: out of bounds, already seen pair or non-matching character
            if (row < 0 or row == hBound or col < 0 or col == vBound or (row, col) in seen or board[row][col] != word[i]):
                return False
            
            # base case: word fully found
            if i == len(word) - 1:
                return True
            
            # Exploring neighbor cells (N, S, W, E)
            seen.add((row, col))
            found = (backtrack(i + 1, row - 1, col) or  # North
                    backtrack(i + 1, row + 1, col) or   # South
                    backtrack(i + 1, row, col - 1) or   # West
                    backtrack(i + 1, row, col + 1))     # East
            seen.remove((row, col))
            
            return found

        # We don't know where the word starts, so we run the algorithm starting from every grid cell
        for row in range(hBound):
            for col in range(vBound):
                if backtrack(0, row, col):
                    return True
        return False