class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = ""

        # --- opened = how many '(' are there currently
        # --- closed = how many ')' are there currently
        def backtrack(opened, closed):
            nonlocal curr

            # base condition: a complete valid string
            if len(curr) == 2 * n:
                res.append(curr)
                return
            
            # Take only valid combinations
            if opened < n:
                curr += '('  # add
                backtrack(opened + 1, closed)  # explore
                curr = curr[:-1]  # revert
            if opened > closed:
                curr += ')'  # add
                backtrack(opened, closed + 1)  # explore
                curr = curr[:-1]  # revert

        backtrack(0, 0)
        return res