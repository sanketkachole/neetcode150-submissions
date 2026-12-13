class Solution:
    def rob(self, nums: List[int]) -> int:

        # if len(nums) == 1:
        #     return nums[0]   

        # def rob_linear(houses):
            
        #     if len(houses) == 1:
        #         return houses[0]
                
        #     dp = [0] * len(houses)
        #     dp[0] = houses[0]
        #     dp[1] = max(houses[0], houses[1])
            
        #     for i in range(2, len(houses)):
        #         rob_current = houses[i] + dp[i-2]
                
        #         skip_current = dp[i-1]
                
        #         dp[i] = max(rob_current, skip_current)
            
        #     return dp[-1]
            
        # return max(
        #         rob_linear(nums[0:-1]),
        #         rob_linear(nums[1:])
        # )




        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses):
            n = len(houses)
            dp = [0] * (n)
            dp[0] = houses[0]
            if n >= 2:
                dp[1] = max(houses[0],houses[1])
            
            for i in range(2, n):
                rob = houses[i] + dp[i-2]
                skip = dp[i-1]
                dp[i] = max(rob, skip)
            return dp[-1]
            
        first_array = nums[:-1]
        second_array = nums[1:]

        return max(rob_linear(first_array), rob_linear(second_array))

		
























