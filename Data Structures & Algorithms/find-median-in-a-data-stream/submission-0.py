class MedianFinder:

    def __init__(self):
        self.data = []

    def addNum(self, num: int) -> None:
        self.data.append(num)
        self.data.sort()

    def findMedian(self) -> float:
        l = len(self.data)
        a = l // 2
        if l % 2 == 0:
            return (self.data[a] + self.data[a-1]) / 2
        else:
            return self.data[a]
        