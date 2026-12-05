class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        def list_sol(stones):
            stones.sort()
            while(len(stones) > 2):
                
                stones_copy = stones[:-2].copy()
                stones_copy.append(abs(stones[-1] - stones[-2]))
                stones = stones_copy.copy()
                stones.sort()
            
            if len(stones) == 1:
                return stones[0]
            if len(stones) == 2:
                return abs(stones[1] - stones[0])

        def heap_sol(stones):

            heapq.heapify_max(stones)
            while(len(stones) > 2):
                a = heapq.heappop_max(stones)
                b = heapq.heappop_max(stones)
                heapq.heappush_max(stones, abs(a-b))
            
            if len(stones) == 1:
                return stones[0]
            if len(stones) == 2:
                return abs(stones[1] - stones[0])

        return heap_sol(stones)
        return list_sol(stones)            

