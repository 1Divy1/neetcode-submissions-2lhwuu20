class Solution:
    def rob(self, nums: List[int]) -> int:
        # Space optimized solution
        # Time: O(n)
        # Space: O(1)

        def helper(arr):
            rob1 = rob2 = 0
            for n in arr:
                newRob = max(rob1 + n, rob2)
                rob1 = rob2
                rob2 = newRob
            return rob2

        return max(nums[0], helper(nums[:-1]), helper(nums[1:]))