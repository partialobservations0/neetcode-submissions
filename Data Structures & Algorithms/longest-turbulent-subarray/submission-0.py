class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        # lets try a dp solution
        # idea is that
        # if arr[i+1] > arr[i] 
        # then dp_ineg[i+1] = dp_ineg[i] + 1
        
        # if arr[i+1] < arr[i]
        # then dp_ipos[i+1] = dp_ipos[i] + 1

        dp_ineg = [1]*(len(arr)) # i is smaller than i - 1
        dp_ipos = [1]*(len(arr)) # i is bigger than i - 1

        for i in range(1,len(arr)):
            if arr[i] > arr[i-1]:
                dp_ipos[i] = dp_ineg[i-1] + 1
            elif arr[i] < arr[i-1]:
                dp_ineg[i] = dp_ipos[i-1] + 1
        
        return max(max(dp_ineg), max(dp_ipos))
