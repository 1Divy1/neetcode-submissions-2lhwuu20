class Solution:
    def rob(self, nums: List[int]) -> int:
        def dfs(i, stop, memo):
            if i > stop:
                return 0
            if memo[i] != -1:
                return memo[i]
            memo[i] = max(dfs(i + 2, stop, memo) + nums[i], dfs(i + 1, stop, memo))
            return memo[i]

        firstRange = dfs(0, len(nums) - 2, {i:-1 for i in range(len(nums) - 1)})
        secondRange = dfs(1, len(nums) - 1, {i:-1 for i in range(1, len(nums))})
        
        return max(nums[0],firstRange, secondRange)