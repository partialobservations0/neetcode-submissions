from itertools import combinations
class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        sol = []

        def backtrack(start,curr):
            if len(curr) == k:
                sol.append(curr.copy())
                return
            for i in range(start, n+1):
                curr.append(i)
                backtrack(i+1,curr)
                curr.pop()
        backtrack(1,[])
        return sol



        #def backtrack(i, curr):
        #    if i > n:
        #        if len(curr) == k:
        #            sol.append(curr.copy())
        #        return
        #    curr.append(i)
        #    backtrack(i+1, curr)
        #    curr.pop()
        #    backtrack(i+1, curr)
        #backtrack(1,[])
        #return sol

