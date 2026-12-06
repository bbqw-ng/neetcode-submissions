class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k= k
        self.heap = nums
        heapq.heapify_max(nums)
        

    def add(self, val: int) -> int:
        heapq.heappush_max(self.heap, val)
        #need to get top k
        top_k = [heapq.heappop_max(self.heap) for x in range(self.k)]
        for x in range(self.k):
           heapq.heappush_max(self.heap, top_k[x])
        return top_k[self.k-1]

        
        
