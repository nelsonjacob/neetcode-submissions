import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
                
        k_closest = []


        def get_euclidean_distance(point):
            return ((point[0] ** 2) +  (point[1] ** 2)) ** 0.5


        heapq.heapify(k_closest)
        for i, point in enumerate(points):



            distance = -get_euclidean_distance(point)
            if i < k:
                heapq.heappush(k_closest, (distance, point))
                continue
            
            if k_closest[0][0] < distance: # further from zero indicates it is a larger number
                heapq.heappushpop(k_closest, (distance, point))
            
        return [val[1] for val in k_closest]
