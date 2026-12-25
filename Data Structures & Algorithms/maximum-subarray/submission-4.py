class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        # main idea is that if the previous sum is 
        # greater than zero than current pos number
        # plus the sum is going to be greater
        # tan the curr pos num

        prev_sum = 0
        sol = -1*float('inf')
        for i, curr in enumerate(nums):
            # if at any time prev_sum < curr 
            # start a new prev_sum
            prev_sum = prev_sum + curr
            sol = max(prev_sum, sol, curr)
            if prev_sum <= curr:
                prev_sum = curr
        return sol