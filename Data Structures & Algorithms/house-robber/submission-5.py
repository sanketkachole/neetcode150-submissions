class Solution:
    def rob(self, nums: List[int]) -> int:
        # memo = {}
        # def dfs(i):
        #     if i >= len(nums):
        #         return 0
        #     if i in memo:
        #         return memo[i]
            
        #     memo[i] = max(nums[i] + dfs(i+2), dfs(i+1))
        #     return memo[i]
        # return dfs(0)



        # Create the empty dp array with zeros in iterating
        dp = [0] * (len(nums))
        # initialize the base case for first two houses	
        dp[0] = nums[0]
        if len(nums) >= 2:
            dp[1] = max(nums[0], nums[1])
            
        # for loop for iterating the remaining houses from 2 till last house
        for i in range(2, len(nums)):
            rob = nums[i] + dp[i - 2]
            skip = dp[i - 1]
            dp[i] = max(rob, skip)
        return dp[-1]

        