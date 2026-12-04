import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
                
        k_closest = []

        def get_neg_squared_distance(x, y):
            return -(x ** 2 + y ** 2)

        for i, point in enumerate(points):
            neg_dist = get_neg_squared_distance(point[0], point[1])
            
            if i < k:
                heapq.heappush(k_closest, (neg_dist, point))
            elif neg_dist > k_closest[0][0]:
                heapq.heappushpop(k_closest, (neg_dist, point))

        return [val[1] for val in k_closest]