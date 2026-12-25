class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        
        
        def maxArray(nums):
            sol = -1*float('inf')
            prev_sum = 0
            for i,n in enumerate(nums):
                prev_sum = prev_sum + n
                sol = max(prev_sum,sol,n)
                if prev_sum < n:
                    prev_sum = n
            return sol

        def minArray(nums):
            sol = float('inf')
            prev_sum = 0
            for i,n in enumerate(nums):
                prev_sum = prev_sum + n
                sol = min(prev_sum,sol,n)
                if prev_sum > n:
                    prev_sum = n
            return sol

        total = sum(nums)
        max_subarray = maxArray(nums)
        min_subarray = minArray(nums)
        if max_subarray < 0:
            return max_subarray
        return max(max_subarray, total-min_subarray)
