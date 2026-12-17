import heapq
import math

class MedianFinder:

    def __init__(self):
        self.first = []
        self.second = []
        self.median = 0

    def addNum(self, num: int) -> None:
        if num < self.median:
            heapq.heappush_max(self.first, num)
        else:
            heapq.heappush(self.second, num)
        
        sizeDiff = len(self.first) - len(self.second)
        if sizeDiff > 1:
            temp = heapq.heappop_max(self.first)
            heapq.heappush(self.second, temp)
        elif sizeDiff < -1:
            temp = heapq.heappop(self.second)
            heapq.heappush_max(self.first, temp)
        
        

    def findMedian(self) -> float:
        sizeDiff = len(self.first) - len(self.second)
        if sizeDiff == 1:
            self.median = self.first[0]
        elif sizeDiff == 0:
            self.median = (self.first[0] + self.second[0]) / 2
        elif sizeDiff == -1:
            self.median = self.second[0]
        return self.median
    
    # Silly
    # even:bool = (len(self.first) + len(self.second)) % 2
    # if even:
            #     self.median = self.first[0]
            # else:
            #     self.median = (self.first[0] + self.second[0]) / 2
        
            # if even:
            #     self.median = self.second[0]
            # else:
            #     self.median = (self.first[0] + self.second[0]) / 2
        