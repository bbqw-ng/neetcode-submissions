class MedianFinder:

    def __init__(self):
        #since its asking for a sorted array
        self.h1 = [] #upper half (min heap)
        self.h2 = [] #loewr half( max heap)
        
    def addNum(self, num: int) -> None:
        heapq.heappush(self.h1, num)
        heapq.heappush_max(self.h2, heapq.heappop(self.h1))
        if len(self.h2) > len(self.h1):
            heapq.heappush(self.h1, heapq.heappop_max(self.h2))
        
    def findMedian(self) -> float:
        #if even number, we take one from h1 and one from h2
        if len(self.h1) == len(self.h2):
            return (self.h1[0] + self.h2[0]) / 2
        #if odd number, we take from h1
        else:
            return self.h1[0]
"""
        b1 2 3 4 5 6 7f
        minheaph1 = 7 6 5 
        maxheaph2 = 1 2 3 4

        5 3 7 2
        minh1 = 7 5 
        maxh2 = 2 3

        3 7 2
        h1 = 7 3
        h2 = 2 

        3 7 2 8 1 9 5
        min h1 9 8 7
        max h2 1 2 3

        1 2 3
        minh1 3 2
        maxh2 1 
        """

            
