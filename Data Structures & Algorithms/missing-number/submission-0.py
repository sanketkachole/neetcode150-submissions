class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        missing = 0

        for i in range(n + 1):
            missing ^= i

        for i in nums:
            missing ^= i

        return missing