class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            #we want to calculate the distance to the origin
            distance = math.sqrt((0-point[0])**2 + (0-point[1])**2)
            package = (distance, point)
            heapq.heappush(heap, package)
        
        return [heapq.heappop(heap)[1] for x in range(k)]

            
