class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = stones
        heapq.heapify_max(max_heap)
        while len(max_heap) > 1:
            f,s = heapq.heappop_max(max_heap), heapq.heappop_max(max_heap)
            difference = abs(f-s)
            
            if difference != 0:
                heapq.heappush_max(max_heap, difference)
            print(max_heap)

        if max_heap:
            return heapq.heappop(max_heap)
        return 0
        

