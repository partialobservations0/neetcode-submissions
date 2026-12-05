
from collections import Counter, deque
import heapq
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        q = deque()
        c = Counter(tasks)

        priorities = [(freq, task) for task, freq in c.items()]
        heapq.heapify_max(priorities)

        currTime = 0

        while priorities or q:
            currTime += 1

            # Release tasks whose cooldown has expired
            if q and q[0][2] <= currTime:
                remaining, task, _ = q.popleft()
                heapq.heappush_max(priorities, (remaining, task))

            if priorities:
                remaining, task = heapq.heappop_max(priorities)

                if remaining - 1 > 0:
                    q.append((remaining - 1, task, currTime + n + 1))

        return currTime
