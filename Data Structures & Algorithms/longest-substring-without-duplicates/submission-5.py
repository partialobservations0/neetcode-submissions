class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s: return 0
        if len(s) == 1:
            return 1
        if len(s) == 2 and len(set(s)) == 2:
            return 2

        def two_pointers(s):
            i = 0
            j = i+1
            sol = 1
            chars = set(s[i:j])
            while(True):
                if j >= len(s):
                    break
                if s[j] not in chars:
                    chars.add(s[j])
                    sol = max(sol, j-i+1)
                    j += 1
                else:
                    chars.remove(s[i])
                    i += 1
            return sol
        return two_pointers(s)   
        
        
        def brute_force(s):
            sol = -1*float('inf')
            for i in range(len(s)):
                for j in range(i+1, len(s)+1):
                    if len(set(s[i:j])) == len(s[i:j]):
                        sol = max(sol, len(s[i:j]))
            return 0 if sol == -1*float('inf') else sol
        
        return brute_force(s)