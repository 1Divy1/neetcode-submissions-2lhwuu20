class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def dfs(i, stop, memo):
            if i > stop:
                return 0
            if memo[i] != -1:
                return memo[i]
            memo[i] = max(dfs(i + 2, stop, memo) + nums[i], dfs(i + 1, stop, memo))
            return memo[i]

        return (
            max(
                dfs(0, len(nums) - 2, {i:-1 for i in range(len(nums) - 1)}), 
                dfs(1, len(nums) - 1, {i:-1 for i in range(1, len(nums))})
            )
        )