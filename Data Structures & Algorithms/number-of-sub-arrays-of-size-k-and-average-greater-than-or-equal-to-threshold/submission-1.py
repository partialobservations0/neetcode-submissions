class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        
        if len(arr) < k:
            return []
        if len(arr) == k:
            if sum(arr) / len(arr) >= threshold:
                return 1 
        count = 0
        init = sum(arr[0:k])
        j = 0
        i = k
        while(i < len(arr)): 
            if init / k >= threshold:
                count += 1
            init = init - arr[j] 
            init = init + arr[i] 
            j+=1
            i+=1
        if init / k >= threshold:
            count += 1
        return count