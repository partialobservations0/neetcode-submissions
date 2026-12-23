
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sol = []
        _store = {}
        for i,num in enumerate(nums):
            _store[num] = i
        
        for i,n in enumerate(nums):
            if target-n in _store:
                if i!=_store[target-n]:
                    return [i, _store[target-n]]
        return [0,0]