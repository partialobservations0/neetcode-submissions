class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        # simplest solution first lets check it for a given array of size k
        def sliding_win(nums):
            # lets maintain sliding window and updated indexes for 
            # each entry
            mydict = {}
            for i, n in enumerate(nums):
                if n in mydict:
                    if abs(mydict[n] - i) <= k:
                        return True 
                mydict[n] = i
            return False

        return sliding_win(nums)



        def check_dups(nums):
            if len(set(nums)) == len(nums):
                return False
            else:
                return True

        def main_slow(nums): 
            if k >= len(nums):
                return check_dups(nums)

            for i in range(0, len(nums) - k):
                if check_dups(nums[i:i+k+1]):
                    return True
            return False
        return main_slow(nums)