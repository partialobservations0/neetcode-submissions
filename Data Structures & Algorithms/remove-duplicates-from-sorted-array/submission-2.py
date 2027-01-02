class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) < 2: return 1
        i = 0
        j = 0

        while j < len(nums):
            nums[i] = nums[j]
            while j < len(nums) and nums[j] == nums[i]:
                j += 1
            i += 1
        return i

        

                