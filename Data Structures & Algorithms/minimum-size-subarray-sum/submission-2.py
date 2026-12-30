class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # brute force
        if not nums: return 0 
        if len(nums) == 1: 
            if nums[0] >= target:
                return 1
            else:
                return 0
        if max(nums) >= target:
            return 1

        def two_points(target, nums):
            i = 0
            j = 1
            sol = 1000000
            curr = sum(nums[i:j])
            
            while True:
                if curr < target:
                    if j>=len(nums):
                        break
                    curr += nums[j]
                    j += 1
                else: 
                    sol = min(j-i, sol)
                    curr -= nums[i]
                    i+=1
                
            return 0 if sol == 1000000 else sol
        return two_points(target, nums)


        #return bforce(target,nums)
        def bforce(target, nums):
            sols = []
            for i in range(0,len(nums)):
                j = i+1
                while(j <= len(nums)):
                    if sum(nums[i:j]) >= target:
                        sols.append(j - i)
                        break
                    j += 1
            if not sols:
                return 0
            return min(sols)