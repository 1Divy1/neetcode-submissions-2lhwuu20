class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = {i:-1 for i in range(len(nums))}

        def dfs(i):
            if i >= len(nums):
                return 0
            if memo[i] != -1:
                return memo[i]

            currPath = dfs(i + 2)
            if i + 2 < len(nums) and memo[i + 2] == -1:
                memo[i + 2] = currPath
            currPath += nums[i]

            newPath = dfs(i + 1)
            if i + 1 < len(nums) and memo[i + 1] == -1:
                memo[i + 1] = newPath
                
            return max(currPath, newPath)

        return dfs(0)