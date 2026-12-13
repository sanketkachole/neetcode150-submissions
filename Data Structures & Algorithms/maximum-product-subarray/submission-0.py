class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        # initialize current_max, currnet_min and overall_max
        current_max = nums[0]
        current_min = nums[0]
        overall_max = nums[0]

        # iterate throgh the array starting form index 1
        for i in range(1, len(nums)):
                    # calculate three candiate proudcts
                    # 1. current element alone (start a new subarray)
            current_element = nums[i]
                    # 2. previous maximum product x current element
            previous_max_product = current_max * current_element
                    # 3. previous minimum product x current element
            previous_min_product = current_min * current_element
                    # update current_max with largest candiate
            current_max = max(previous_max_product, previous_min_product, current_element)
                    # update current_min with minimum candidate
            current_min = min(previous_max_product, previous_min_product, current_element)
                    # update overall_max if current_max is larger
            overall_max = max(overall_max, current_max)
        # return overall_max
        return overall_max
