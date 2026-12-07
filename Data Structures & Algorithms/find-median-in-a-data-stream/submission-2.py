class MedianFinder:

    def __init__(self):
        #self.data = []
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large,num)
        else:
            heapq.heappush_max(self.small, num)

        if len(self.small) > len(self.large) + 1: 
            val = heapq.heappop_max(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush_max(self.small, val)
        #heapq.heappush(self.data, num)
        #self.data.append(num)
        #self.data.sort()

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]
        return (self.large[0] + self.small[0]) / 2

        #l = len(self.data) 
        #a = l // 2
        #if l % 2 == 0:
        #    return (self.data[a] + self.data[a-1]) / 2
        #else:
        #    return self.data[a]
        