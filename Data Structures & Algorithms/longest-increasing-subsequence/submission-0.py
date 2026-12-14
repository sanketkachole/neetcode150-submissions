class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

	
        memo = {}

        def dfs(i, j):
            
            if i == len(nums):
                return 0
                
            if (i, j) in memo:
                return memo[(i, j)]

            skip = dfs(i + 1, j)
            include = 0
            if j is None or nums[i] > nums[j]:
                include = 1 + dfs(i + 1, i)
            
            memo[(i,j)] = max(include, skip)
            return memo[(i,j)]
            
        return dfs(0, None)


